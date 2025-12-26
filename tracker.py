from expense import Expense

FILE_NAME = "expenses.txt"

class ExpenseTracker:

    def add_expense(self):
        date = input("Enter date (DD-MM-YYYY): ")
        category = input("Enter category (Food/Travel/etc): ")
        amount = float(input("Enter amount: "))
        note = input("Enter note: ")

        expense = Expense(date, category, amount, note)

        with open(FILE_NAME, "a") as file:
            file.write(expense.to_string())

        print("✅ Expense added successfully")

    def view_expenses(self):
        try:
            with open(FILE_NAME, "r") as file:
                print("\nDATE\t\tCATEGORY\tAMOUNT\tNOTE")
                print("-" * 50)
                for line in file:
                    date, category, amount, note = line.strip().split(",")
                    print(f"{date}\t{category}\t{amount}\t{note}")
        except FileNotFoundError:
            print("No expenses found")

    def category_summary(self):
        summary = {}

        try:
            with open(FILE_NAME, "r") as file:
                for line in file:
                    _, category, amount, _ = line.strip().split(",")
                    summary[category] = summary.get(category, 0) + float(amount)

            print("\n--- Category Wise Summary ---")
            for cat, total in summary.items():
                print(f"{cat}: ₹{total}")

        except FileNotFoundError:
            print("No expenses found")

    def budget_check(self):
        budget = float(input("Enter monthly budget: "))
        total = 0

        try:
            with open(FILE_NAME, "r") as file:
                for line in file:
                    _, _, amount, _ = line.strip().split(",")
                    total += float(amount)

            print(f"\nTotal Expenses: ₹{total}")
            if total > budget:
                print("⚠️ Warning: Budget Exceeded!")
            else:
                print("✅ You are within the budget")

        except FileNotFoundError:
            print("No expenses found")
