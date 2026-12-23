
from flask import Flask, request, redirect, url_for, render_template_string

app = Flask(__name__)

# Temporary storage for books
books = []

# Automatically generated book ID
next_book_id = 1


# HTML page
HTML_PAGE = """
<!DOCTYPE html>
<html>
<head>
    <title>Library Book Tracker</title>
    <style>
        body {
            font-family: Arial;
            background-color: #f2f2f2;
            margin: 40px;
        }

        .container {
            background: white;
            padding: 25px;
            border-radius: 10px;
        }

        input, button {
            padding: 10px;
            margin: 5px;
        }

        table {
            width: 100%;
            border-collapse: collapse;
            margin-top: 20px;
        }

        th, td {
            padding: 12px;
            border: 1px solid #ddd;
            text-align: left;
        }

        th {
            background-color: #333;
            color: white;
        }

        button {
            cursor: pointer;
        }
    </style>
</head>

<body>

<div class="container">

    <h1>Library Book Tracker</h1>
<p>Welcome to our Library Management System!</p>
<p>Manage your books, track issued books and monitor availability.</p>

    <h3>Add New Book</h3>

    <form action="/add" method="POST">

        <input type="text"
               name="title"
               placeholder="Book Title"
               required>

        <input type="text"
               name="author"
               placeholder="Author Name"
               required>

        <button type="submit">Add Book</button>

    </form>

    <h2>Book List</h2>

    <table>

        <tr>
            <th>ID</th>
            <th>Title</th>
            <th>Author</th>
            <th>Status</th>
            <th>Borrower</th>
            <th>Action</th>
        </tr>

        {% for book in books %}

        <tr>

            <td>{{ book.id }}</td>
            <td>{{ book.title }}</td>
            <td>{{ book.author }}</td>
            <td>{{ book.status }}</td>
            <td>{{ book.borrower or '-' }}</td>

            <td>

                {% if book.status == "Available" %}

                <form action="/issue/{{ book.id }}" method="POST">

                    <input type="text"
                           name="borrower"
                           placeholder="Student Name"
                           required>

                    <button type="submit">Issue</button>

                </form>

                {% else %}

                <form action="/return/{{ book.id }}" method="POST">

                    <button type="submit">Return</button>

                </form>

                {% endif %}

            </td>

        </tr>

        {% endfor %}

    </table>

</div>

</body>
</html>
"""


# Display all books
@app.route("/")
def home():

    return render_template_string(
        HTML_PAGE,
        books=books
    )


# Add a new book
@app.route("/add", methods=["POST"])
def add_book():

    global next_book_id

    title = request.form.get("title", "").strip()
    author = request.form.get("author", "").strip()

    if title and author:

        book = {
            "id": next_book_id,
            "title": title,
            "author": author,
            "status": "Available",
            "borrower": ""
        }

        books.append(book)

        next_book_id += 1

    return redirect(url_for("home"))


# Issue a book
@app.route("/issue/<int:book_id>", methods=["POST"])
def issue_book(book_id):

    borrower = request.form.get("borrower", "").strip()

    for book in books:

        if book["id"] == book_id:

            if book["status"] == "Available" and borrower:

                book["status"] = "Issued"
                book["borrower"] = borrower

            break

    return redirect(url_for("home"))


# Return a book
@app.route("/return/<int:book_id>", methods=["POST"])
def return_book(book_id):

    for book in books:

        if book["id"] == book_id:

            book["status"] = "Available"
            book["borrower"] = ""

            break

    return redirect(url_for("home"))


# Start Flask server
if __name__ == "__main__":

    app.run(host="0.0.0.0", port=5000)
