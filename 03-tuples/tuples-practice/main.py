
# Create a tuple containing student information
student = ("Tinnah", "4314G", "Computer Science", 4)

# Display the student tuple and the number of items it contains
print(student)
print(len(student))

# Access individual items using positive and negative indexing
print(student[0])
print(student[2])
print(student[-1])

# Access multiple items using tuple slicing
print(student[:2])
print(student[2:])

# Unpack the tuple into individual variables
(name, reg_no, course, year) = student

# Display the unpacked variables
print(name)
print(reg_no)
print(course)
print(year)

# Convert the tuple into a list to allow modification
student_list = list(student)

# Update the student's year of study
student_list[-1] = 3

# Convert the modified list back into a tuple
student = tuple(student_list)
print(student)

# Create a tuple containing the student's units
units = ("Python", "Database", "Networking", "Python", "AI")

# Count how many times Python appears in the tuple
print(units.count("Python"))

# Find the index of Networking in the tuple
print(units.index("Networking"))
