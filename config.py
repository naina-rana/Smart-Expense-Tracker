import os

# Project Name
PROJECT_NAME = "Smart Expense Tracker"

# Base Directory
BASE_DIR = os.path.dirname(os.path.abspath(__file__))

# Data Folder
DATA_DIR = os.path.join(BASE_DIR, "data")

# File Paths
USERS_FILE = os.path.join(DATA_DIR, "users.json")
EXPENSE_FILE = os.path.join(DATA_DIR, "expenses.json")
BUDGET_FILE = os.path.join(DATA_DIR, "budgets.json")

# Date Format
DATE_FORMAT = "%Y-%m-%d"

# Password Settings
MIN_PASSWORD_LENGTH = 8

# Expense Categories
EXPENSE_CATEGORIES = [
    "Food",
    "Travel",
    "Shopping",
    "Bills",
    "Health",
    "Education",
    "Other"
]

# Default Budget
DEFAULT_BUDGET = 0

# Messages
SUCCESS_MESSAGE = "Operation completed successfully!"
ERROR_MESSAGE = "Something went wrong!"
INVALID_CHOICE = "Invalid choice! Please try again."