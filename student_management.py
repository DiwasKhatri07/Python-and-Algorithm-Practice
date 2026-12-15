"""
Your mission: Build a student management system using Python.

Requirements:
1. Add a new student.
2. Display all students.
3. Search students by name.
4. Update student marks.
5. Delete a student.
6. Calculate the average marks.
7. Save student records in a .txt file.
Bonus:
- Use dictionaries.
- Add unique student IDs.
- Use functions for each operation.
- Load saved records when the program starts.
Concepts: Dictionaries, lists, functions, loops, file handling, and exception handling.

You're moving beyond beginner-level exercises now. Keep practicing clean code, not just making the program run!
"""

import time 

student = []
total = 2300
student_data = {}
def student_ui():
    print("///---------------- Management Of School ----------------///")
    print("1 - Display Total Number To  Student  ")
    print(" 2 - Add A new Student")
    print("3 - Search students by name.")
    print("4 - Update the Student Name ")
    print(" 5 - Delete The Student (SYMN NO. )")
    print("6 - Display The result status  ")

    user = int(input("Enter Which Featrues You Need (1,2) - "))
    if user == 1:
        return display(total)
    
def display(total):
    print(f"{total} Here is The Total Number of Student")

def add(student):
    time.sleep(2)
    add = input("You want to add student (yes / no ) - ")
    return saving(student_data)

def saving(student_data):
    roll = int(input('Enter Student Roll NO . - '))
    name = input("Enter The Student Name - ").upper()
    clas = input('Enter The Student Class - ').lower()

    result = print(f"{roll}, {name} , {clas}")
    result.append(student)
    print('saved')

def search(student):
    ask = input('What User id you need - ')
    if ask == student:
        print("Here")




#### This for now this has been updated daily mark my words :D

