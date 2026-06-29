from fastapi import FastAPI

app  = FastAPI()

books = [
    {"id": 1, "title": "Python Basic", "quantity": 12},
    {"id": 2, "title": "FastAPI Beginner", "quantity": 3},
    {"id": 3, "title": "Clean Code", "quantity": 5},
    {"id": 4, "title": "Database Design", "quantity": 0},
    {"id": 5, "title": "Web API Design", "quantity": 20}
]

@app.get('/books/low-stock')
def get_book_low_quantity():
    list_book = []

    for book in books:
        quantity = book.get("quantity")

        if quantity is None or quantity < 0:
            continue

        if quantity <= 5:
            list_book.append(book)

    if not list_book:
        return {
            "message": "Không có sách nào sắp hết hàng",
            "data": []
        }

    return {
        "message": "Danh sách sách sắp hết hàng",
        "data": list_book
    }