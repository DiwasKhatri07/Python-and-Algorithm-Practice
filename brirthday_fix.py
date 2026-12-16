
import datetime
import json
import os

FILE = "birthday.json"
birthday = []


# Load saved birthdays
def load_b():
    global birthday

    if os.path.exists(FILE):
        try:
            with open(FILE, "r") as file:
                birthday = json.load(file)
        except (json.JSONDecodeError, OSError):
            birthday = []


# Save birthdays
def save_b():
    with open(FILE, "w") as file:
        json.dump(birthday, file, indent=4)

    print("Birthday saved successfully!")


# Add birthday
def add_b():
    try:
        name = input("Enter Name: ").strip()

        yy = int(input("Enter Year: "))
        mm = int(input("Enter Month: "))
        dd = int(input("Enter Day: "))

        date = datetime.date(yy, mm, dd)

        new_birthday = {
            "name": name,
            "yy": yy,
            "mm": mm,
            "dd": dd
        }

        birthday.append(new_birthday)
        save_b()

        print(f"Birthday added: {name} - {date}")

    except ValueError:
        print("Please enter valid information!")


# Display birthdays
def display_b():
    if not birthday:
        print("No birthdays saved!")
        return

    for b in birthday:
        print("----------------")
        print(f"Name: {b['name']}")
        print(f"Year: {b['yy']}")
        print(f"Month: {b['mm']}")
        print(f"Day: {b['dd']}")


# Search birthday
def search_b():
    name = input("Enter name to search: ").strip().lower()

    for b in birthday:
        if b["name"].lower() == name:
            print("Birthday Found!")
            print(b)
            return

    print("Birthday not found!")


# Delete birthday
def delete_b():
    name = input("Enter name to delete: ").strip().lower()

    for b in birthday:
        if b["name"].lower() == name:
            birthday.remove(b)
            save_b()
            print("Birthday deleted successfully!")
            return

    print("Name not found!")


# Check today's birthday
def check_b():
    today = datetime.date.today()

    for b in birthday:
        if b["mm"] == today.month and b["dd"] == today.day:
            print(f"Today is {b['name']}'s birthday!")

    print("Birthday check completed!")


# Calculate days until birthday
def calcu_b():
    today = datetime.date.today()

    name = input("Enter name: ").strip().lower()

    for b in birthday:
        if b["name"].lower() == name:
            next_birthday = datetime.date(
                today.year, b["mm"], b["dd"]
            )

            if next_birthday < today:
                next_birthday = datetime.date(
                    today.year + 1, b["mm"], b["dd"]
                )

            remaining = (next_birthday - today).days

            print(f"{remaining} days until {b['name']}'s birthday!")
            return

    print("Name not found!")


# Main menu
def birthday_ui():
    while True:
        print("\n===== BIRTHDAY REMINDER =====")
        print("1 - Add Birthday")
        print("2 - Display All Birthdays")
        print("3 - Search By Name")
        print("4 - Delete Birthday")
        print("5 - Check Today's Birthday")
        print("6 - Calculate Days")
        print("7 - Exit")

        try:
            user = int(input("Enter your choice: "))

            if user == 1:
                add_b()
            elif user == 2:
                display_b()
            elif user == 3:
                search_b()
            elif user == 4:
                delete_b()
            elif user == 5:
                check_b()
            elif user == 6:
                calcu_b()
            elif user == 7:
                print("Goodbye!")
                break
            else:
                print("Invalid choice!")

        except ValueError:
            print("Enter a valid number!")


load_b()
birthday_ui()
