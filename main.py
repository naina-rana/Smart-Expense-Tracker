from modules.auth import register_user, login_user

print("=" * 50)
print("      SMART EXPENSE TRACKER")
print("=" * 50)
print("Track Expenses . Save Money . Stay Organized")
print("=" * 50)

def show_menu():
   print("\n======MAIN MENU=====")
   print("1. Login")
   print("2. Register")
   print("3. Exit")
   print("=" * 30) 

while True:
 
 show_menu()

 choice = input("Enter your choice : ")

 if choice == "1":
        login_user()
 elif choice == "2":
        register_user()
 elif choice == "3":
    print("\nThank you for using Smart Expense Tracker.")
    print("Visit Again!")
    break
 else:
    print("Invalid Choice! Please try again.")