# Book reservation and booking history

from library import books

bookings = {}


def reserve_book():
    try:
        user = input("Enter your name: ").strip()
        if not user:
            print("Name cannot be empty.")
            return

        book_id = int(input("Enter book ID: "))

        if book_id not in books:
            print("Invalid book ID.")
        elif not books[book_id]["available"]:
            print("Sorry! This book is already booked.")
        else:
            books[book_id]["available"] = False
            bookings[user] = book_id
            print("Book reserved successfully!")
    except ValueError:
        print("Please enter a valid number.")


def view_bookings():
    print("\n--- My Bookings ---")
    user = input("Enter your name: ").strip()

    if user in bookings:
        book_id = bookings[user]
        print("Name:", user)
        print("Book:", books[book_id]["name"])
    else:
        print("No bookings found.")