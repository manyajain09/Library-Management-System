from utils import books

def add():
    book_id = int(input("Enter Book ID: "))
    title = input("Enter Book Title: ")

    if book_id in books:
        print(" Book ID already exists!")
    else:
        books[book_id] = {"title": title, "available": True}
        print(" Book added successfully!")