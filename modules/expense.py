import json
from datetime import datetime
from config import EXPENSE_FILE, EXPENSE_CATEGORIES


def load_expenses():
    try:
        with open(EXPENSE_FILE, "r") as file:
            return json.load(file)
    except (FileNotFoundError, json.JSONDecodeError):
        return []


def save_expenses(data):
    with open(EXPENSE_FILE, "w") as file:
        json.dump(data, file, indent=4)


# Add Income
def add_income(email):
    data = load_expenses()

    print("\n----- Add Income -----")

    source = input("Enter income source: ")

    try:
        amount = float(input("Enter income amount: "))
        if amount <= 0:
            print("Amount must be greater than 0!")
            return
    except ValueError:
        print("Invalid amount!")
        return

    income = {
        "email": email,
        "type": "income",
        "title": source,
        "amount": amount,
        "date": datetime.now().strftime("%Y-%m-%d")
    }

    data.append(income)
    save_expenses(data)

    print("Income added successfully!")


# Add Expense
def add_expense(email):
    data = load_expenses()

    print("\n----- Add Expense -----")

    title = input("Enter expense title: ")

    print("\nExpense Categories:")
    for i, category in enumerate(EXPENSE_CATEGORIES, 1):
        print(f"{i}. {category}")

    try:
        choice = int(input("Select category: "))
        category = EXPENSE_CATEGORIES[choice - 1]
    except (ValueError, IndexError):
        print("Invalid category!")
        return

    try:
        amount = float(input("Enter expense amount: "))
        if amount <= 0:
            print("Amount must be greater than 0!")
            return
    except ValueError:
        print("Invalid amount!")
        return

    expense = {
        "email": email,
        "type": "expense",
        "title": title,
        "category": category,
        "amount": amount,
        "date": datetime.now().strftime("%Y-%m-%d")
    }

    data.append(expense)
    save_expenses(data)

    print("Expense added successfully!")


# View Expenses
def view_expenses(email):
    data = load_expenses()

    user_data = [
        item for item in data
        if item["email"] == email and item["type"] == "expense"
    ]

    if not user_data:
        print("No expenses found!")
        return

    print("\n----- Your Expenses -----")

    total = 0

    for i, expense in enumerate(user_data, 1):
        print(f"""
Expense No: {i}
Title: {expense['title']}
Category: {expense['category']}
Amount: ₹{expense['amount']}
Date: {expense['date']}
-------------------------
""")
        total += expense["amount"]

    print(f"Total Expense: ₹{total}")


# View Income
def view_income(email):
    data = load_expenses()

    income_data = [
        item for item in data
        if item["email"] == email and item["type"] == "income"
    ]

    if not income_data:
        print("No income found!")
        return

    print("\n----- Your Income -----")

    total = 0

    for income in income_data:
        print(f"""
Source: {income['title']}
Amount: ₹{income['amount']}
Date: {income['date']}
-------------------------
""")
        total += income["amount"]

    print(f"Total Income: ₹{total}")


# Delete Expense
def delete_expense(email):
    data = load_expenses()

    expenses = [
        item for item in data
        if item["email"] == email and item["type"] == "expense"
    ]

    if not expenses:
        print("No expenses available!")
        return

    view_expenses(email)

    try:
        number = int(input("Enter expense number to delete: "))
        delete_item = expenses[number - 1]

        data.remove(delete_item)
        save_expenses(data)

        print("Expense deleted successfully!")

    except (ValueError, IndexError):
        print("Invalid choice!")


# Total Balance
def get_balance(email):
    data = load_expenses()

    income = 0
    expense = 0

    for item in data:
        if item["email"] == email:
            if item["type"] == "income":
                income += item["amount"]
            else:
                expense += item["amount"]

    return income - expense