'''
Python Challenge: Expense Tracker

Goal: Create a program to track daily expenses.
Features
1. Add an expense.
2. Display all expenses.
3. Search expense by name.
4. Delete an expense.
5. Calculate total expenses.
6. Save data in JSON.
Data Structure
expenses = [    {"name": "Food", "amount": 200},    {"name": "Travel", "amount": 100}]


Function Structure
def add_expense():    passdef display_expenses():    passdef search_expense():    passdef delete_expense():    passdef total_expenses():    passdef save_data():    passdef load_data():    pass


Good Hints
Feature	Hint
Add	append()
Display	for loop
Search	.lower()
Delete	remove()
Total	sum()
Save	json.dump()
Load	json.load()
Bonus: Show the highest expense using max().

Concepts: Lists, dictionaries, functions, loops, JSON, exception handling.

Build order: Add → Display → Search → Delete → Total → Save/Load.

'''


import json 
import os 

FILE = "expense.json"
expense = []


# load_e()
# save_e()
# add_e()
# display_e()
# search_e()
# delete_e()
# total_e()
# expense_ui()


def load_e():
    global expense

    if os.path.exists(FILE):
        try:
            with open(FILE , "r") as file:
                expense = json.load(file)
        except (json.JSONDecodeError , OSError):
            expense = []

def save_e():
    with open(FILE , "w") as file:
        json.dump(expense, file , indent=4)
    print("Expense Saved")

def add_e():
    name = input("Enter Your Expense Name - ")

    if not name:
        print("Expnenses Cannot Be empty lol")
        return 
    
    amount = int(input("Enter Your Amount ON THat - "))

    new_expense = {
        "name" : name ,
        "amount" : amount
    }

    expense.append(new_expense)
    save_e()

    print("YOUR EXPENSES IS ADDED")

def display_e():
    if not expense:
        print("No Expenses Added By YOU")
        return

    for e in expense:
        print(f"Name - {e['name']}")
        print(f"Amount - {e['amount']}")

def search_e():
    name = input("Enter Expenses Name - ").strip().lower()

    for e in expense:
        if e["name"].lower() == name:
            print('Expense Found On Db')
            print(e)
            return
    print("Expense Not Found")

def delete_e():
    name = input("Enter Expense Name You Want To Delete - ").strip().lower()

    for e in expense:
        if e["name"].lower() == name:
            expense.remove(e)
            save_e()
            print("Expense Deleted ")
            return

    print("Not Found")

def total_e():
    try:
        for e in expense:
            if e["amount"]:
                sum.expense(e)
                print(a)
                return

        print("Failed")

def expense_ui():
    while True:
        print("-------------- Expense APP ----------------")
        print("1 - Add Expenses Catogories")
        print("2 - Display All Svaed Expenses")
        print("3 - Search Any Expenses On Database")
        print("4 - Calculate The Total Of That All Expenses Amount ")
        print("5 - Delete Any Expenses")
        print("6 - Exit The Expense UI")

        try:
            user = int(input("Enter Your Choice : "))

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
                print("Exiting -----")
                break
            else:
                print("Invalid")

        except ValueError:
            print("Must Be Valid")
            


load_e()
expense_ui()

#this is my capacity i am practicing daily for more perfections 
