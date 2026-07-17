import json
from config import BUDGET_FILE, EXPENSE_FILE, EXPENSE_CATEGORIES


def load_budgets():
    try:
        with open(BUDGET_FILE, "r") as file:
            return json.load(file)
    except (FileNotFoundError, json.JSONDecodeError):
        return []


def save_budgets(data):
    with open(BUDGET_FILE, "w") as file:
        json.dump(data, file, indent=4)


def load_expenses():
    try:
        with open(EXPENSE_FILE, "r") as file:
            return json.load(file)
    except (FileNotFoundError, json.JSONDecodeError):
        return []


def budget_planner(email):

    budgets = load_budgets()

    print("\n========== SET BUDGET ==========")

    print("\nSelect Category")

    for i, category in enumerate(EXPENSE_CATEGORIES, start=1):
        print(f"{i}. {category}")

    try:
        choice = int(input("\nEnter your choice: "))
        category = EXPENSE_CATEGORIES[choice - 1]
    except (ValueError, IndexError):
        print("Invalid category!")
        return

    try:
        limit = float(input("Enter Monthly Budget: ₹"))
        if limit <= 0:
            print("Budget must be greater than 0!")
            return
    except ValueError:
        print("Invalid amount!")
        return

    # Update existing budget
    for budget in budgets:
        if budget["email"] == email and budget["category"] == category:
            budget["limit"] = limit
            save_budgets(budgets)
            print("\nBudget updated successfully!")
            return

    budgets.append({
        "email": email,
        "category": category,
        "limit": limit
    })

    save_budgets(budgets)

    print("\nBudget set successfully!")


def view_budget(email):

    budgets = load_budgets()
    expenses = load_expenses()

    user_budget = [b for b in budgets if b["email"] == email]

    if not user_budget:
        print("\nNo Budget Found!")
        return

    print("\n========== YOUR BUDGET ==========")

    for budget in user_budget:

        spent = 0

        for expense in expenses:

            if (
                expense.get("email") == email
                and expense.get("type") == "expense"
                and expense.get("category") == budget["category"]
            ):
                spent += expense["amount"]

        remaining = budget["limit"] - spent

        print(f"""
Category : {budget['category']}
Budget   : ₹{budget['limit']}
Spent    : ₹{spent}
Remaining: ₹{remaining}
------------------------------
""")

        if remaining < 0:
            print("⚠ Budget Exceeded!")

        elif remaining <= budget["limit"] * 0.1:
            print("⚠ Warning! Only 10% budget left.")


def budget_menu(email):

    while True:

        print("""
========== BUDGET MENU ==========
1. Set Budget
2. View Budget
3. Back
=================================
""")

        choice = input("Enter your choice: ")

        if choice == "1":
            budget_planner(email)

        elif choice == "2":
            view_budget(email)

        elif choice == "3":
            break

        else:
            print("Invalid Choice!")