
# Program 272: enumerate() Function in Python

# Example 1: Display list elements with their indexes.

fruits = ["Apple", "Mango", "Banana", "Orange"]

print("Fruit List:")

# enumerate() provides both index and value.
for index, fruit in enumerate(fruits):

    # Display the index and fruit name.
    print(index, fruit)


# Example 2: Start indexing from 1.

students = ["Rohini", "Priya", "Sneha", "Amit"]

print("\nStudent List:")

# start=1 makes indexing begin from 1 instead of 0.
for index, student in enumerate(students, start=1):

    # Display student number and name.
    print(index, student)


# Example 3: Use enumerate() with a string.

name = "PYTHON"

print("\nCharacters with Index:")

# Retrieve each character with its index.
for index, character in enumerate(name):

    print(index, character)


# Expected Output:
# Fruit List:
# 0 Apple
# 1 Mango
# 2 Banana
# 3 Orange
#
# Student List:
# 1 Rohini
# 2 Priya
# 3 Sneha
# 4 Amit
#
# Characters with Index:
# 0 P
# 1 Y
# 2 T
# 3 H
# 4 O
# 5 N
