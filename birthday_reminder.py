"""
## **Birthday Reminder – Python Project**

**Libraries (no installation needed):**

```
import datetime
import json
```

**Concepts you'll use:**

- Dictionaries
- Functions
- `if/else`
- Loops
- File handling
- Exception handling

**Features to build:**

1. Add birthday.
2. Display all birthdays.
3. Search by name.
4. Delete birthday.
5. Check today's birthdays.
6. Calculate days until birthday.
7. Save data in `birthdays.json`.

**Hints:**

- Store names and dates in a dictionary.
- Use `input()` to collect information.
- Use `json.dump()` to save.
- Use `json.load()` to load.
- Use `datetime` to calculate remaining days.

**Your first challenge:** Build the Add Birthday and Display Birthdays features. Don't copy full code!
"""

import datetime 
import json 
import os 

FILE = "brithday.json"
birthday = []

def display_b():
    global birthday

    if os.path.exists(FILE):
        try:
            with open(FILE , "r") as file:
                birthday = json.load(file)
        except (json.JSONDecodeError, OSError):
            birthday = []

def save_b():
    with open(FILE , "w") as file:
        json.dumps(birthday , file , indent=4)


def add_b():
    yy = int(input("Enter Your Birthday Date (2009 / like this : )"))
    mm = int(input("Enter Your Months (12) / like this : "))
    dd = int(input("Enter Your Days (07)/ like this : "))

    date = datetime.date(yy , mm , dd)
    print(f"Here is Your Birthday Date : {date}")

    brithday = {
        "yy" : yy
        "mm" : mm
        "dd" : dd
    }

    birthday.append(birthday)
    save_b()

    print("Birthday ADDED AND SAVED ")

    except ValueError:
        print("Please enter valid information!")

def display_b():
    if not brithday:
        print("No Birthday Saved")

    for b in brithday:
        print("-----------")
        print(f"yy: {b['yy']}")
        print(f"mm: {b['mm']}")
        print(f"dd: {b['dd']}")

def search_b():
    date = int(input("Enter The Birthday Date : ")).strip().lower()


    for b in birthday:
        if b["yy"].lower() == date:
            print("Found :D")
            print(b)
            return
    print('Not Found Bcc :.>')

def delete_b():
    try:
        date = int(input("Enter Date Of Birth to delete - "))

        for b in birthday:
            if b["yy"] == date:
                brirthday.remove(b)
                save_b()
                print("Birthday Delete Successfull")
                return
            print("YY Not found")
    except ValueError:
        print('Inavild :SSD')


def birthday_ui():
    print('1 - ADD  BIRTHDAY ')
    print('2 - Display All Saved Birthday ')
    print('3 - Search By Name ')
    print('4 - Delete Birthday ')
    print('5 - Check Anyone Birthday')
    print('6 - Calculate Days ')
    print('7 - Save Birthday ON jsoon File')

    user = int(input('Enter Which ? -> : '))
    if user == "1":
        return add_b()
    elif user == '2':
        return display_b()
    elif user == "3":
        return search_b()
    elif user == "4" :
        return delete_b()
    elif user == "5":
        return check_b()
    elif user == "6 ":
        return calcu_b()
    elif user == "7":
        return save_b()
    else:
        exitt = input('If you want to exit enter - yes / no :').lower()
        if exitt == "yes"
        exit()
        else :
            continue

display_b()
birthday_ui()


#this is capacity lets practice more on next day :DDD