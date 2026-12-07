
# Student Course Registration Manager
# Practising Python Set Operations

# 1. Creating two sets of students
python_students = {"Tinnah", "Davvy", "Abbie"}
database_students = {"Peris", "Tinnah", "Paul"}

# Displaying the sets
print(python_students)
print(database_students)

# Finding the number of students in each set
print(len(python_students))
print(len(database_students))


# 2. Adding students to the sets

# add() adds one item to a set
python_students.add("Christine")

# update() adds multiple items to a set
database_students.update({"Brian", "Mercy"})

print(python_students)
print(database_students)


# 3. Removing students from the sets

# remove() removes a specified item
python_students.remove("Davvy")

# discard() removes an item without causing an error if it doesn't exist
python_students.discard("John")

# pop() removes an arbitrary item from the set
database_students.pop()

print(python_students)
print(database_students)


# 4. Performing set operations

# union() combines elements from both sets
print(python_students.union(database_students))

# intersection() finds elements common to both sets
print(python_students.intersection(database_students))

# difference() finds elements in the first set but not the second
print(python_students.difference(database_students))

# symmetric_difference() finds elements that are not common to both sets
print(python_students.symmetric_difference(database_students))


# 5. Checking subsets and supersets

# issubset() checks whether all elements in one set exist in another
print(python_students.issubset(database_students))

# issuperset() checks whether one set contains all elements of another
print(python_students.issuperset(database_students))
