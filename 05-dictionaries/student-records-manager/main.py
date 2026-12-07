
# Student Records Manager
# Practising Python Dictionaries

# 1. Creating a nested dictionary to store student records
students = {
    "4314G": {
        "name": "Tinnah",
        "course": "Computer Science",
        "year": 3
    },

    "4320G": {
        "name": "Brian",
        "course": "Information Technology",
        "year": 2
    }
}

# Displaying all student records
print(students)

# Counting the number of students
print(len(students))


# 2. Accessing values in nested dictionaries
print(students["4314G"]["name"])
print(students["4320G"]["course"])
print(students["4314G"]["year"])

# Displaying all registration numbers
print(students.keys())


# 3. Updating existing student records

# Updating Brian's year of study
students["4320G"]["year"] = 3

# Updating Tinnah's course
students["4314G"]["course"] = "Software Engineering"

# Adding a new student record
students["4330G"] = {
    "name": "Peris",
    "course": "Computer Science",
    "year": 3
}

print(students)


# 4. Removing a student record

# Removing Peris using her registration number
students.pop("4330G")

# Displaying the remaining student records
print(students)

# Counting the remaining students
print(len(students))


# 5. Accessing dictionary values using values()

# Displaying the names of all students
for x in students.values():
    print(x["name"])


# 6. Using items() to access key-value pairs

# Displaying all details in Tinnah's record
print(students["4314G"].items())


# 7. Copying a dictionary
students_copy = students.copy()
print(students_copy)


# 8. Looping through nested dictionaries

# Displaying each student's registration number and details
for y, obj in students.items():
    print("Registration Number:", y)

    for z in obj:
        print(z, ":", obj[z])
