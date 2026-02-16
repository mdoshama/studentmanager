import os
import json

FILE_NAME = "students.json"

def load_students():
    if not os.path.exists(FILE_NAME):
        with open(FILE_NAME, "w") as file:
            json.dump([], file)
    with open(FILE_NAME, "r") as file:
        try:
            return json.load(file)
        except json.JSONDecodeError:
            # File empty or corrupted
            return []

def save_students(students):
    with open(FILE_NAME, "w") as file:
        json.dump(students, file, indent=4)

students = load_students()

def add_student():
    name = input("Enter student name: ")
    age = int(input("Enter student age: "))
    student = {"name": name, "age": age}
    students.append(student)
    save_students(students)
    print("Student added and saved!\n")

def view_students():
    if not students:
        print("No students found.\n")
        return
    for index, student in enumerate(students, start=1):
        print(f"{index}. Name: {student['name']}, Age: {student['age']}")
    print()

def menu():
    while True:
        print("1. Add Student")
        print("2. View Students")
        print("3. Exit")
        choice = input("Choose an option: ")
        if choice == "1":
            add_student()
        elif choice == "2":
            view_students()
        elif choice == "3":
            print("Goodbye!")
            break
        else:
            print("Invalid choice. Try again.\n")

menu()
