from utils import books, issued_books
import datetime

def calculate_fine(days_late):
    fine = 0
    week = 1
    rate = 10

    while days_late > 0:
        days_in_week = min(days_late, 7)
        fine += days_in_week * rate
        week += 1
        rate = rate * week
        days_late -= days_in_week

    return fine


def return_book():
    book_id = int(input("Enter Book ID to return: "))

    if book_id in issued_books:
        today = datetime.date.today()
        issue_info = issued_books[book_id]

        issue_date = issue_info["issue_date"]
        allowed_days = issue_info["days"]

        total_days = (today - issue_date).days
        late_days = total_days - allowed_days

        print(f"\n Total days used: {total_days}")

        if late_days > 0:
            fine = calculate_fine(late_days)
            print(f" Late by {late_days} days")
            print(f" Fine: ₹{fine}")
        else:
            print(" Returned on time")

        books[book_id]["available"] = True
        del issued_books[book_id]

    else:
        print(" Invalid Book ID!")