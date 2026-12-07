
# Create an empty shopping list
shoppinglist = []

# Ask the user to enter the first item and add it to the list
item = input("Enter first item: ").capitalize()
shoppinglist.append(item)

# Ask the user to enter the second item and add it to the list
item = input("Enter second item: ").capitalize()
shoppinglist.append(item)

# Ask the user to enter the third item and add it to the list
item = input("Enter third item: ").capitalize()
shoppinglist.append(item)

# Ask the user to enter the fourth item and add it to the list
item = input("Enter fourth item: ").capitalize()
shoppinglist.append(item)

# Ask the user to enter the fifth item and add it to the list
item = input("Enter fifth item: ").capitalize()
shoppinglist.append(item)

# Display all items in the shopping list
print(shoppinglist)

# Display the total number of items in the shopping list
print(len(shoppinglist))

# Update the second item in the list to Apple
shoppinglist[1] = "Apple"
print(shoppinglist)

# Remove the last item from the shopping list
shoppinglist.pop()
print(shoppinglist)

# Arrange the shopping list items in alphabetical order
shoppinglist.sort()
print(shoppinglist)

# Reverse the current order of the shopping list
shoppinglist.reverse()
print(shoppinglist)
