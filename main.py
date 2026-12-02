
students = []

def add_student():
    name = input("Enter student name: ")
    students.append(name)
    print("Student added successfully!")

def show_students():
    if not students:
        print("No students found!")
    else:
        print("\nStudent List:")
        for i, name in enumerate(students, start=1):
            print(f"{i}. {name}")

def search_student():
    name = input("Enter name to search: ")

    if name in students:
        print("Student found!")
    else:
        print("Student not found!")

def delete_student():
    name = input("Enter name to delete: ")

    if name in students:
        students.remove(name)
        print("Student deleted!")
    else:
        print("Student not found!")

while True:
    print("\n===== STUDENT MANAGEMENT =====")
    print("1. Add Student")
    print("2. Show Students")
    print("3. Search Student")
    print("4. Delete Student")
    print("5. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":
        add_student()
    elif choice == "2":
        show_students()
    elif choice == "3":
        search_student()
    elif choice == "4":
        delete_student()
    elif choice == "5":
        print("Goodbye!")
        break
    else:
        print("Invalid choice!")
