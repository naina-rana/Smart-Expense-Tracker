import json
from config import EXPENSE_FILE


def load_expenses():
    try:
        with open(EXPENSE_FILE, "r") as file:
            return json.load(file)
    except (FileNotFoundError, json.JSONDecodeError):
        return []


def monthly_report(email):

    data = load_expenses()
    from datetime import datetime
    month = input("Enter month (YYYY-MM): ):").strip()
    try:
        datetime.strptime(month, "%Y-%m")
    except ValueError:
        print("Invalid format! Please enter month as YYYY-MM.")
        return

    if len(month) != 7 or month[4] != "-":
        print("Invalid format! Please enter month as YYYY-MM.")
        return

    total = 0
    found = False

    print("\n----- Monthly Report -----")

    for item in data:

        if (
            item.get("email") == email
            and item.get("type") == "expense"
            and item.get("date", "").startswith(month)
        ):

            print(f"""
Title: {item['title']}
Category: {item.get('category', 'N/A')}
Amount: ₹{item['amount']}
Date: {item['date']}
-------------------------
""")

            total += item["amount"]
            found = True

    if not found:
        print("No expense found for this month")

    print(f"Total Expense for {month}: ₹{total}")