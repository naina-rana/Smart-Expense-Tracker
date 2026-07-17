from modules.expense import (
    add_income,
    add_expense,
    view_expenses,
    view_income,
    get_balance
)
from modules.search import search_expense
from modules.reports import monthly_report
from modules.budget import budget_menu


def dashboard(username, email):

    while True:

        balance = get_balance(email)

        print("\n" + "=" * 50)
        print("         SMART EXPENSE TRACKER")
        print("=" * 50)

        print(f"\nWelcome, {username}")
        print(f"Current Balance : ₹{balance}")

        print("\n1. Add Income")
        print("2. Add Expense")
        print("3. View Expenses")
        print("4. Search Expense")
        print("5. Monthly Report")
        print("6. Budget Menu")
        print("7. View Income")
        print("8. Logout")

        choice = input("\nEnter your choice: ")

        if choice == "1":
            add_income(email)

        elif choice == "2":
            add_expense(email)

        elif choice == "3":
            view_expenses(email)

        elif choice == "4":
            search_expense(email)

        elif choice == "5":
            monthly_report(email)

        elif choice == "6":
            budget_menu(email)

        elif choice == "7":
            view_income(email)

        elif choice == "8":
            print("\nLogout Successful!")
            break

        else:
            print("\nInvalid Choice! Please try again.")