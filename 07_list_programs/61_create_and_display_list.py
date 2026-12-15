

# Program 61: Create and Display a List

# Create a list containing fruit names.
fruits = ["apple", "banana", "mango", "orange"]

# Display the complete list.
print("Fruits list:", fruits)

# Access individual elements using indexes.
# Python indexing starts from 0.
print("First fruit:", fruits[0])
print("Second fruit:", fruits[1])
print("Last fruit:", fruits[-1])

# Display all elements using a for loop.
print("All fruits:")

for fruit in fruits:

    # Print each fruit one by one.
    print(fruit)

# Expected Output:
# Fruits list: ['apple', 'banana', 'mango', 'orange']
# First fruit: apple
# Second fruit: banana
# Last fruit: orange
# All fruits:
# apple
# banana
# mango
# orange
