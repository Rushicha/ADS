
# Student Record Management Using Dictionary

students = {}

while True:

    print("\n===== STUDENT RECORD MANAGEMENT =====")
    print("1. Insert Student")
    print("2. Search Student")
    print("3. Update Student")
    print("4. Delete Student")
    print("5. Display All Students")
    print("6. Exit")

    choice = int(input("Enter your choice: "))

    # 1. INSERT
    if choice == 1:

        roll = int(input("Enter Roll Number: "))

        if roll in students:
            print("Student already exists!")
        else:
            name = input("Enter Student Name: ")
            marks = float(input("Enter Student Marks: "))

            students[roll] = {
                "name": name,
                "marks": marks
            }

            print("Student inserted successfully!")

    # 2. SEARCH
    elif choice == 2:

        roll = int(input("Enter Roll Number to Search: "))

        if roll in students:
            print("Student Found!")
            print("Roll Number:", roll)
            print("Name:", students[roll]["name"])
            print("Marks:", students[roll]["marks"])
        else:
            print("Student not found!")

    # 3. UPDATE
    elif choice == 3:

        roll = int(input("Enter Roll Number to Update: "))

        if roll in students:
            name = input("Enter New Name: ")
            marks = float(input("Enter New Marks: "))

            students[roll]["name"] = name
            students[roll]["marks"] = marks

            print("Student record updated!")
        else:
            print("Student not found!")

    # 4. DELETE
    elif choice == 4:

        roll = int(input("Enter Roll Number to Delete: "))

        if roll in students:
            del students[roll]
            print("Student deleted successfully!")
        else:
            print("Student not found!")

    # 5. DISPLAY
    elif choice == 5:

        if not students:
            print("No student records available!")
        else:
            print("\nAll Student Records:")

            for roll, details in students.items():
                print("--------------------")
                print("Roll Number:", roll)
                print("Name:", details["name"])
                print("Marks:", details["marks"])

    # 6. EXIT
    elif choice == 6:

        print("Program terminated!")
        break

    else:
        print("Invalid choice! Please try again.")
