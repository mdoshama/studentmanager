students =[]

def add_student():
    name = input("Enter your name: ")
    age = int(input("Enter your age: "))

    student = {
        "name":name,
        "age":age
    }

    students.append(student)
    print("Student added successfully")
    view_students()

def view_students():
    if not students:
        print("No students found")
        return

    for index, student in enumerate(students, start=1):
        print(f"{index}. Name: {student['name']}, Age: {student['age']}")
    print()


def menu():
    print("Welcome to Student Manager")
    print("1. Add student")
    print("2. View students")
    print("3. Exit")
    choice = int(input("Enter your choice: "))

    if choice == 1:
        add_student()
    elif choice == 2:
        view_students()
    elif choice == 3:
        print("Thank you for using Student Manager")
        exit()
    else:
        print("Invalid choice")

menu()