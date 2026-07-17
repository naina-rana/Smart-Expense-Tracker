import json
from config import USERS_FILE, MIN_PASSWORD_LENGTH
from modules.dashboard import dashboard


def register_user():

    try:
        with open(USERS_FILE, "r") as file:
            users = json.load(file)
    except (FileNotFoundError, json.JSONDecodeError):
        users = []

    # Username
    while True:
        username = input("Enter your username: ").strip()

        if username == "":
            print("Username cannot be empty!")
        else:
            break

    # Email
    while True:
        email = input("Enter your email address: ").strip()

        if "@" not in email or "." not in email:
            print("Please enter a valid email address!")
            continue

        email_exists = False

        for user in users:
            if user["email"].lower() == email.lower():
                email_exists = True
                break

        if email_exists:
            print("Email already registered! Please login.")
            return

        break

    # Password
    while True:
        password = input("Enter your password: ")

        if len(password) < MIN_PASSWORD_LENGTH:
            print(f"Password must contain at least {MIN_PASSWORD_LENGTH} characters!")
        else:
            break

    new_user = {
        "username": username,
        "email": email,
        "password": password
    }

    users.append(new_user)

    with open(USERS_FILE, "w") as file:
        json.dump(users, file, indent=4)

    print("\nRegistration Successful!")
    print(f"Welcome {username}!")


def login_user():

    try:
        with open(USERS_FILE, "r") as file:
            users = json.load(file)
    except (FileNotFoundError, json.JSONDecodeError):
        print("No registered users found!")
        return

    email = input("Enter your email: ").strip()
    password = input("Enter your password: ")

    for user in users:

        if (
            user["email"].lower() == email.lower()
            and user["password"] == password
        ):
            print("\nLogin Successful!")
            dashboard(user["username"], user["email"])
            return

    print("Invalid Email or Password!")