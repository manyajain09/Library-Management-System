from utils import books, issued_books
import datetime

def issue():
    book_id = int(input("Enter Book ID to issue: "))

    if book_id in books and books[book_id]["available"]:
        name = input("Enter Student Name: ")
        days = int(input("Enter number of days: "))
        issue_date = datetime.date.today()

        books[book_id]["available"] = False

        issued_books[book_id] = {
            "name": name,
            "issue_date": issue_date,
            "days": days
        }

        print("\n Book Issued Successfully!")
        print(f"Issue Date: {issue_date}")

        print("\n⚠️ Fine Policy:")
        print("1st week → ₹10/day")
        print("2nd week → ₹20/day")
        print("3rd week → ₹60/day")
        print("... increasing continuously")

    else:
        print("❌ Book not available!")