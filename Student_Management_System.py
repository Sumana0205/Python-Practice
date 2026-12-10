students = {}

def add_student():
    name = input("Enter student name: ")
    marks = float(input("Enter student marks: "))
    students[name] = marks
    print("Student added successfully!")

def display_students():
    if not students:
        print("No student records found.")
    else:
        for name, marks in students.items():
            print(name, ":", marks)

def search_student():
    name = input("Enter student name to search: ")
    if name in students:
        print(name, ":", students[name])
    else:
        print("Student not found.")

def calculate_average():
    if students:
        average = sum(students.values()) / len(students)
        print("Average marks:", average)
    else:
        print("No records available.")

while True:
    print("\nSTUDENT MANAGEMENT SYSTEM")
    print("1. Add Student")
    print("2. Display Students")
    print("3. Search Student")
    print("4. Calculate Average")
    print("5. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":
        add_student()
    elif choice == "2":
        display_students()
    elif choice == "3":
        search_student()
    elif choice == "4":
        calculate_average()
    elif choice == "5":
        break
    else:
        print("Invalid choice!")
