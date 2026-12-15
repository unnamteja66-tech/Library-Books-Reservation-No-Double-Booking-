# Library book details and availability

books = {
    1: {"name": "Python Programming", "available": True},
    2: {"name": "Java Programming", "available": True},
    3: {"name": "HTML and CSS", "available": True},
    4: {"name": "Data Structures", "available": True},
    5: {"name": "Computer Networks", "available": True}
}


def display_books():
    print("\n--- Available Library Books ---")
    for book_id, book in books.items():
        status = "Available" if book["available"] else "Booked"
        print(f"{book_id}. {book['name']} - {status}")
