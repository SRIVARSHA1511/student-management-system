students = {}

while True:
    print("\n--- Student Management System ---")
    print("1. Add Student")
    print("2. View Students")
    print("3. Search Student")
    print("4. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":
        roll = input("Enter Roll Number: ")
        name = input("Enter Name: ")
        students[roll] = name
        print("Student Added Successfully!")

    elif choice == "2":
        if students:
            print("\nStudent Records:")
            for roll, name in students.items():
                print(f"Roll No: {roll}, Name: {name}")
        else:
            print("No student records found.")

    elif choice == "3":
        roll = input("Enter Roll Number: ")
        if roll in students:
            print("Student Name:", students[roll])
        else:
            print("Student not found.")

    elif choice == "4":
        print("Thank you!")
        break

    else:
        print("Invalid choice.")