students = []

def show_menu():
    print("=" * 40)
    print("Student Management System V1.0.0")
    print("1. Add Student Information")
    print("2. Delete Student Information")
    print("3. Edit Student Information")
    print("4. Query all student information")
    print("0. Exit the system")
    print("=" * 40)

def add_student():
    name = input("Please enter the new student's name:")
    gender = input("Please enter the new student's gender:")
    phone = input("Please enter the new student phone number:")
    students.append({"name": name, "gender": gender, "phone": phone})
    print("Added successfully!")

def delete_student():
    if not students:
        print("No student information.")
        return
    name = input("Please enter the student's name to delete:")
    for s in students:
        if s["name"] == name:
            students.remove(s)
            print("Deleted successfully!")
            return
    print("Student not found.")

def edit_student():
    if not students:
        print("No student information.")
        return
    name = input("Please enter the student's name to edit:")
    for s in students:
        if s["name"] == name:
            s["gender"] = input("Please enter the new gender:")
            s["phone"] = input("Please enter the new phone number:")
            print("Edited successfully!")
            return
    print("Student not found.")

def query_students():
    if not students:
        print("No student information.")
        return
    print("Student information is as follows:")
    print("=" * 40)
    print(f"{'No.':<5}{'Name':<10}{'Gender':<10}{'Phone Number'}")
    for i, s in enumerate(students, 1):
        print(f"{i:<5}{s['name']:<10}{s['gender']:<10}{s['phone']}")
    print("=" * 40)

def main():
    while True:
        show_menu()
        choice = input("Please enter the number corresponding to the function:")
        if choice == "1":
            add_student()
        elif choice == "2":
            delete_student()
        elif choice == "3":
            edit_student()
        elif choice == "4":
            query_students()
        elif choice == "0":
            print("Exiting the system. Goodbye!")
            break
        else:
            print("Invalid input, please try again.")

if __name__ == "__main__":
    main()
