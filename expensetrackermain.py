from tracker import ExpenseTracker

tracker = ExpenseTracker()

while True:
    print("\n--- Smart Expense & Budget Tracker ---")
    print("1. Add Expense")
    print("2. View All Expenses")
    print("3. Category-wise Summary")
    print("4. Budget Check")
    print("5. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":
        tracker.add_expense()
    elif choice == "2":
        tracker.view_expenses()
    elif choice == "3":
        tracker.category_summary()
    elif choice == "4":
        tracker.budget_check()
    elif choice == "5":
        print("Thank you for using Expense Tracker 💸")
        break
    else:
        print("❌ Invalid choice")
