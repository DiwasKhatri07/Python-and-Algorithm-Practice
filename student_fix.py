
import json
import os

FILE = "students.txt"
students = []


# Load saved students
def load_students():
    global students

    if os.path.exists(FILE):
        try:
            with open(FILE, "r") as file:
                students = json.load(file)
        except (json.JSONDecodeError, OSError):
            students = []


# Save students
def save_students():
    with open(FILE, "w") as file:
        json.dump(students, file, indent=4)


# Add student
def add_student():
    try:
        roll = int(input("Enter Student ID: "))

        if any(s["id"] == roll for s in students):
            print("Student ID already exists!")
            return

        name = input("Enter Student Name: ").strip()
        marks = float(input("Enter Student Marks: "))

        if not name or not 0 <= marks <= 100:
            print("Invalid name or marks!")
            return

        student = {
            "id": roll,
            "name": name,
            "marks": marks
        }

        students.append(student)
        save_students()

        print("Student added successfully!")

    except ValueError:
        print("Please enter valid information!")


# Display students
def display_students():
    if not students:
        print("No students found!")
        return

    for s in students:
        print("--------------------")
        print(f"ID: {s['id']}")
        print(f"Name: {s['name']}")
        print(f"Marks: {s['marks']}")


# Search student
def search_student():
    name = input("Enter student name: ").strip().lower()

    for s in students:
        if s["name"].lower() == name:
            print("Student Found!")
            print(s)
            return

    print("Student not found!")


# Update marks
def update_marks():
    try:
        roll = int(input("Enter Student ID: "))

        for s in students:
            if s["id"] == roll:
                marks = float(input("Enter new marks: "))

                if not 0 <= marks <= 100:
                    print("Marks must be between 0 and 100!")
                    return

                s["marks"] = marks
                save_students()

                print("Marks updated successfully!")
                return

        print("Student not found!")

    except ValueError:
        print("Invalid input!")


# Delete student
def delete_student():
    try:
        roll = int(input("Enter Student ID: "))

        for s in students:
            if s["id"] == roll:
                students.remove(s)
                save_students()
                print("Student deleted successfully!")
                return

        print("Student not found!")

    except ValueError:
        print("Invalid ID!")


# Calculate average
def calculate_average():
    if not students:
        print("No student records available!")
        return

    average = sum(s["marks"] for s in students) / len(students)

    print(f"Average Marks: {average:.2f}")


# Main menu
def main_menu():
    while True:
        print("\n===== STUDENT MANAGEMENT SYSTEM =====")
        print("1. Add Student")
        print("2. Display Students")
        print("3. Search Student")
        print("4. Update Marks")
        print("5. Delete Student")
        print("6. Calculate Average")
        print("7. Exit")

        choice = input("\nChoose option: ")

        if choice == "1":
            add_student()

        elif choice == "2":
            display_students()

        elif choice == "3":
            search_student()

        elif choice == "4":
            update_marks()

        elif choice == "5":
            delete_student()

        elif choice == "6":
            calculate_average()

        elif choice == "7":
            print("Thank you for using Student Management System!")
            break

        else:
            print("Invalid option!")


# Start program
load_students()
main_menu()
