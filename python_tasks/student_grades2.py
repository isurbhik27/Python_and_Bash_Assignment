students ={
    "Surbhi":90,
    "Rahul":85,
    "Hrs":99
}
while True:
    print("\n Student Grade Management")
    print("1. Add a student")
    print("2. Update a student's grade")
    print("3. Display all grades")
    print("4. Exit")

    choice=input("Enter your choice: ")
    if choice =="1":
        name=input("Enter student name: ")
        if name in students:
          print("Name already exists")
        else:
            grade = int(input("Enter grade: "))
            students[name] = grade
            print("Student added successfully.")

    elif choice == "2":
        name = input("Enter student name: ")

        if name in students:
            grade = int(input("Enter new grade: "))
            students[name] = grade
            print("Grade updated successfully.")
        else:
            print("Student not found.")

    elif choice == "3":
        print("\nAll Student Grades:")
        for name, grade in students.items():
            print(name, ":", grade)

    elif choice == "4":
        print("Exiting program.")
        break

    else:
        print("Invalid choice. Try again.")
        
