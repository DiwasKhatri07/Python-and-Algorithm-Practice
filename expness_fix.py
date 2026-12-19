
import json
import os

FILE = "expense.json"
expense = []


def load_e():
    global expense

    if os.path.exists(FILE):
        try:
            with open(FILE, "r") as file:
                expense = json.load(file)
        except (json.JSONDecodeError, OSError):
            expense = []


def save_e():
    try:
        with open(FILE, "w") as file:
            json.dump(expense, file, indent=4)
        print("Expense Saved!")
    except OSError:
        print("Error saving expenses!")


def add_e():
    name = input("Enter Expense Name: ").strip()

    if not name:
        print("Expense name cannot be empty!")
        return

    try:
        amount = float(input("Enter Amount: "))

        if amount <= 0:
            print("Amount must be greater than zero!")
            return

    except ValueError:
        print("Enter a valid amount!")
        return

    new_expense = {
        "name": name,
        "amount": amount
    }

    expense.append(new_expense)
    save_e()

    print("Expense Added Successfully!")


def display_e():
    if not expense:
        print("No Expenses Found!")
        return

    for e in expense:
        print(f"Name: {e['name']}")
        print(f"Amount: Rs. {e['amount']}")
        print("--------------------")


def search_e():
    name = input("Enter Expense Name: ").strip().lower()

    for e in expense:
        if e["name"].lower() == name:
            print("Expense Found!")
            print(e)
            return

    print("Expense Not Found!")


def delete_e():
    name = input("Enter Expense Name to Delete: ").strip().lower()

    for e in expense:
        if e["name"].lower() == name:
            expense.remove(e)
            save_e()
            print("Expense Deleted!")
            return

    print("Expense Not Found!")


def total_e():
    if not expense:
        print("No Expenses to Calculate!")
        return

    total = sum(e["amount"] for e in expense)
    print(f"Total Expenses: Rs. {total:.2f}")


def highest_e():
    if not expense:
        print("No Expenses Found!")
        return

    highest = max(expense, key=lambda e: e["amount"])

    print("Highest Expense:")
    print(f"Name: {highest['name']}")
    print(f"Amount: Rs. {highest['amount']}")


def expense_ui():
    while True:
        print("\n===== EXPENSE TRACKER =====")
        print("1 - Add Expense")
        print("2 - Display Expenses")
        print("3 - Search Expense")
        print("4 - Calculate Total")
        print("5 - Delete Expense")
        print("6 - Highest Expense")
        print("7 - Exit")

        try:
            user = int(input("Enter Your Choice: "))

            if user == 1:
                add_e()
            elif user == 2:
                display_e()
            elif user == 3:
                search_e()
            elif user == 4:
                total_e()
            elif user == 5:
                delete_e()
            elif user == 6:
                highest_e()
            elif user == 7:
                print("Exiting Expense Tracker!")
                break
            else:
                print("Invalid Option!")

        except ValueError:
            print("Enter a Valid Number!")


load_e()
expense_ui()
