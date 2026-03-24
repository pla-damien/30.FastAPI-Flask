from flask import Flask,jsonify,request

app = Flask(__name__)

books_db = {
    "1": {"id": 1, "title": "Python Basics", "author": "Ali"},
    "2": {"id": 2, "title": "Flask Guide", "author": "Sara"}
}

next_book_id = 3

@app.route("/books",methods=["GET"])
def get_all_books():
    return jsonify({
        "success" : True,
        "data": list(books_db.values()),
        "count" : len(books_db)
    })

@app.route("/books/<id>", methods=["GET"])
def get_book(id):
    if id not in books_db:
        return jsonify({
            "success" : False,
            "error":f"Books {id} not found"
        }),404
    
    return jsonify({
        "success" : True,
        "data": books_db[id]
    })

@app.route("/books", methods = ["POST"])
def create_book():
    global next_book_id

    if not request.is_json:
        return jsonify({
            "success" : False,
            "error":"Content-Type must be application/json"
        }),400
    
    data = request.get_json()

    if not data.get('title') or not data.get("author"):
        return jsonify({
            "success": False,
            "error": "Missing argument"
        }),400
    
    for book in books_db.values():
        if book["title"] == data["title"]:
            return jsonify({
                "success": False,
                "error": f"book {data['title']} already exists"
            }), 409

    new_book = {
        "id": next_book_id,
        "title": data["title"],
        "author" : data["author"]
    }
    books_db[next_book_id] = new_book
    next_book_id += 1 

    return jsonify({
        "success" : True,
        "message": "Book created successfully",
        "data" : new_book
    })

if __name__ == "__main__":
    app.run(debug=True)