students = {
    "Rahul": "A",
    "Priya": "B",
    "Amit": "C"
}

while True:
    print("\n===== Student Grade Management =====")
    print("1. Add New Student")
    print("2. Update Student Grade")
    print("3. Display All Students")
    print("4. Exit")

    choice = input("Enter your choice (1-4): ")

    if choice == "1":
        name = input("Enter student name: ").strip()
        if name in students:
            print("Student already exists!")
        else:
            grade = input("Enter student grade (A-F): ").upper()
            if grade in ["A", "B", "C", "D", "F"]:
                students[name] = grade
                print("Student added successfully!")
            else:
                print("Invalid grade!")

    elif choice == "2":
        name = input("Enter student name: ").strip()
        if name in students:
            grade = input("Enter new grade (A-F): ").upper()
            if grade in ["A", "B", "C", "D", "F"]:
                students[name] = grade
                print("Grade updated successfully!")
            else:
                print("Invalid grade!")
        else:
            print("Student not found!")

    elif choice == "3":
        if students:
            print("\nStudent Grades:")
            for name, grade in students.items():
                print(f"{name}: {grade}")
        else:
            print("No student records available.")

    elif choice == "4":
        print("Exiting Student Grade Management.")
        break
    else:
        print("Invalid choice! Please select 1-4.")
