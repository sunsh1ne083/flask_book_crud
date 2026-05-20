from flask import Flask, render_template, request, jsonify

app = Flask(__name__)

# Хранилище в памяти
books = []
next_id = 1

# ========== REST API для книг ==========

@app.route('/books', methods=['GET'])
def get_books():
    return jsonify(books)

@app.route('/books/<int:id>', methods=['GET'])
def get_book(id):
    book = next((b for b in books if b['id'] == id), None)
    if book is None:
        return jsonify({'error': 'Book not found'}), 404
    return jsonify(book)

@app.route('/books', methods=['POST'])
def create_book():
    global next_id
    data = request.get_json()
    if not data or 'title' not in data or 'author' not in data:
        return jsonify({'error': 'Missing title or author'}), 400
    
    new_book = {
        'id': next_id,
        'title': data['title'],
        'author': data['author'],
        'year': data.get('year', 0)
    }
    books.append(new_book)
    next_id += 1
    return jsonify(new_book), 201

@app.route('/books/<int:id>', methods=['PATCH'])
def update_book(id):
    book = next((b for b in books if b['id'] == id), None)
    if book is None:
        return jsonify({'error': 'Book not found'}), 404
    
    data = request.get_json()
    if 'title' in data:
        book['title'] = data['title']
    if 'author' in data:
        book['author'] = data['author']
    if 'year' in data:
        book['year'] = data['year']
    
    return jsonify(book)

@app.route('/books/<int:id>', methods=['DELETE'])
def delete_book(id):
    global books
    exists = any(b['id'] == id for b in books)
    if not exists:
        return jsonify({'error': 'Book not found'}), 404
    
    books = [b for b in books if b['id'] != id]
    return jsonify({'message': 'Book deleted'}), 200

@app.route('/')
def index():
    return render_template('index.html')

if __name__ == '__main__':
    app.run(debug=True)