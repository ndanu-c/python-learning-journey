
# Student Performance and Grading System

# Collect student information
name = input("Enter your name: ").capitalize()
marks = int(input("Enter your marks: "))

# Validate marks and calculate the student's grade
if marks >= 0 and marks <= 100:
    if marks >= 70:
        grade = "A"
    elif marks >= 60:
        grade = "B"
    elif marks >= 50:
        grade = "C"
    elif marks >= 40:
        grade = "D"
    else:
        grade = "E"

    # Display the student's information
    print(f"Student's name: {name}")
    print(f"Marks: {marks}")
    print(f"Grade: {grade}")

    # Keep the menu running until the user chooses to exit
    running = True

    while running:
        # Display menu options and collect the user's choice
        choice = int(input(
            "Enter your choice 1 (Display student details), "
            "2 (Display student grade), "
            "3 (Display pass/fail status), "
            "4 (Exit): "
        ))

        # Perform an operation based on the selected option
        match choice:
            case 1:
                print(f"Student's name: {name}")
                print(f"Marks: {marks}")
                print(f"Grade: {grade}")

            case 2:
                print(f"Grade: {grade}")

            case 3:
                if marks < 40:
                    print("Fail")
                else:
                    print("Pass")

            case 4:
                print("Exited successfully!")
                break

            case _:
                print("Invalid Choice!")

else:
    print("Enter valid marks!")


# Store multiple students and their academic records
students = {
    "Tinnah": {
        "marks": 85,
        "grade": "A"
    },
    "Brian": {
        "marks": 67,
        "grade": "B"
    },
    "Peris": {
        "marks": 35,
        "grade": "E"
    },
    "Mercy": {
        "marks": 48,
        "grade": "D"
    }
}

# Iterate through the student records and display their results
for x, y in students.items():
    print(f"Student's name: {x}")

    # Check whether each student has passed or failed
    if y["marks"] >= 40:
        print("Pass")
    else:
        print("Fail")

    # Display each student's record details
    for z in y:
        print(f"{z}: {y[z]}")
