from utils import books

def show():
    if len(books) == 0:
        print("📚 No books available")
    else:
        print("\n📚 Book List:")
        for book_id, info in books.items():
            status = "Available" if info["available"] else "Issued"
            print(f"{book_id} → {info['title']} ({status})")