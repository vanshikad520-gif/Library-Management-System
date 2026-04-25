import datetime
from data import books

def add_book():
    name = input("Enter book name: ")
    books[name] = {
        "issued": False,
        "student": None,
        "issue_date": None,
        "days": 0
    }
    print("Book added")

def show_books():
    if not books:
        print("No books available")
    else:
        for b, data in books.items():
            status = "Available" if not data["issued"] else "Issued"
            print(b, "-", status)

def issue_book():
    name = input("Enter book name: ")
    if name in books and not books[name]["issued"]:
        student = input("Enter student name: ")
        days = int(input("Enter days: "))

        books[name]["issued"] = True
        books[name]["student"] = student
        books[name]["issue_date"] = datetime.date.today()
        books[name]["days"] = days

        print("Book issued")
    else:
        print("Book not available")

def calculate_fine(days_late):
    fine = 0
    for i in range(1, days_late + 1):
        fine += 10 * i
    return fine

def return_book():
    name = input("Enter book name: ")

    if name in books and books[name]["issued"]:
        issue_date = books[name]["issue_date"]
        allowed_days = books[name]["days"]
        today = datetime.date.today()

        total_days = (today - issue_date).days

        if total_days > allowed_days:
            late_days = total_days - allowed_days
            fine = calculate_fine(late_days)
            print("Late by", late_days, "days")
            print("Fine =", fine)
        else:
            print("Returned on time")

        books[name] = {
            "issued": False,
            "student": None,
            "issue_date": None,
            "days": 0
        }

    else:
        print("Book not issued")