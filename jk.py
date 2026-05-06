import json

class ExpenseTracker:
    def __init__(self):
        try:
            with open("pro.json", "r") as file:
                self.expenses = json.load(file)
        except FileNotFoundError:
            self.expenses = []

    def add_expense(self):
        exp_id = int(input("Enter ID: "))
        amount = int(input("Enter Amount: "))
        category = input("Enter Category: ")
        note = input("Enter Note: ")
        date = input("Enter Date (YYYY-MM-DD): ")

        expense = {
            "ID": exp_id,
            "Amount": amount,
            "Category": category,
            "Note": note,
            "Date": date
        }

        self.expenses.append(expense)
        print("Expense added successfully")

    def view_expenses(self):
        print("ID | Amount | Category | Note | Date")
        for e in self.expenses:
            print(f"{e['ID']} | {e['Amount']} | {e['Category']} | {e['Note']} | {e['Date']}")

    def filter_category(self, cat):
        print("----- Filtered Expenses -----")
        print("ID | Amount | Category | Note | Date")
        found = False
        for e in self.expenses:
            if e["Category"] == cat:
                print(f"{e['ID']} | {e['Amount']} | {e['Category']} | {e['Note']} | {e['Date']}")
                found = True
        if not found:
            print("No expenses found in this category")

    def delete_expense(self, exp_id):
        for e in self.expenses:
            if e["ID"] == exp_id:
                self.expenses.remove(e)
                print("Expense deleted successfully")
                return
        print("Expense ID not found")

    def total_spending(self):
        total = sum(e["Amount"] for e in self.expenses)
        print("Total Spending:", total)

    def save_data(self):
        with open("pro.json", "w") as file:
            json.dump(self.expenses, file, indent=4)


obj = ExpenseTracker()

while True:
    print("\n===== Expense Tracker =====")
    print("1. Add Expense")
    print("2. View Expenses")
    print("3. Filter Category")
    print("4. Delete Expense")
    print("5. Total Spending")
    print("6. Exit")

    choice = int(input("Enter choice: "))

    if choice == 1:
        obj.add_expense()
        obj.save_data()

    elif choice == 2:
        obj.view_expenses()

    elif choice == 3:
        cat = input("Enter category to filter: ")
        obj.filter_category(cat)

    elif choice == 4:
        exp_id = int(input("Enter Expense ID to delete: "))
        obj.delete_expense(exp_id)
        obj.save_data()

    elif choice == 5:
        obj.total_spending()

    elif choice == 6:
        obj.save_data()
        print("Data saved successfully. Exiting program. Goodbye!")
        break

    else:
        print("Invalid choice")