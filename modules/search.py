import json
from config import EXPENSE_FILE, EXPENSE_CATEGORIES


def load_expenses():
    try:
        with open(EXPENSE_FILE, "r") as file:
            return json.load(file)
    except (FileNotFoundError, json.JSONDecodeError):
        return []


def search_expense(email):

    expenses = load_expenses()

    if not expenses:
        print("\nNo records found!")
        return

    while True:

        print("\n========== SEARCH EXPENSE ==========")
        print("1. Search by Title")
        print("2. Search by Category")
        print("3. Back")

        choice = input("\nEnter your choice: ")

        if choice == "1":

            keyword = input("Enter Expense Title: ").strip().lower()
            found = False

            print("\n----- Search Result -----")

            for expense in expenses:

                if (
                    expense.get("email") == email
                    and expense.get("type") == "expense"
                    and keyword in expense.get("title", "").lower()
                ):

                    print(f"""
Title    : {expense['title']}
Category : {expense['category']}
Amount   : ₹{expense['amount']}
Date     : {expense['date']}
-------------------------
""")
                    found = True

            if not found:
                print("No matching record found!")

        elif choice == "2":

            print("\nExpense Categories")

            for i, category in enumerate(EXPENSE_CATEGORIES, 1):
                print(f"{i}. {category}")

            try:
                option = int(input("\nSelect Category: "))
                category = EXPENSE_CATEGORIES[option - 1].lower()

            except (ValueError, IndexError):
                print("Invalid Category!")
                continue

            found = False

            print("\n----- Search Result -----")

            for expense in expenses:

                if (
                    expense.get("email") == email
                    and expense.get("type") == "expense"
                    and expense.get("category", "").lower() == category
                ):

                    print(f"""
Title    : {expense['title']}
Category : {expense['category']}
Amount   : ₹{expense['amount']}
Date     : {expense['date']}
-------------------------
""")
                    found = True

            if not found:
                print("No matching record found!")

        elif choice == "3":
            break

        else:
            print("Invalid Choice! Please try again.")