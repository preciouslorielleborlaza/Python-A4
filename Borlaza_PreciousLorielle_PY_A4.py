while True:
print("Welcome to the Feature Menu!")
    print("\nStudent Record Menu")
    print("1 - Add Student Record")
    print("2 - View Saved Records")
    print("3 - Exit")

    choice = input("Enter your choice: ")

    if choice == "1":
        # Add Student Record
        name = input("Enter student name: ")
        grade = input("Enter student grade: ")

        with open("students.txt", "a") as file:
            file.write(name + "," + grade + "\n")

        print("Record saved successfully.")

    elif choice == "2":
        # View Saved Records
        try:
            with open("students.txt", "r") as file:
                print("\nSaved Records:")
                for line in file:
                    print(line.strip())
        except FileNotFoundError:
            print("No records found yet.")

    elif choice == "3":
        # Exit program
        print("Exiting program...")
        break

    else:
        print("Invalid choice. Please select 1, 2, or 3.")