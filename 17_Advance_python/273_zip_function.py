
# Program 273: zip() Function in Python

# Example 1: Combine two lists.

names = ["Rohini", "Priya", "Sneha"]

marks = [85, 90, 95]

# zip() combines corresponding elements.
students = zip(names, marks)

print("Student Marks:")

# Convert the zip iterator into a list.
print(list(students))


# Example 2: Use zip() in a for loop.

fruits = ["Apple", "Mango", "Banana"]

prices = [100, 80, 60]

print("\nFruit Prices:")

# Retrieve corresponding fruit and price.
for fruit, price in zip(fruits, prices):

    print(fruit, ":", price)


# Example 3: Combine three lists.

students = ["Rohini", "Priya", "Sneha"]

subjects = ["Python", "Java", "SQL"]

scores = [90, 85, 95]

print("\nStudent Results:")

# zip() combines all three lists position by position.
for student, subject, score in zip(students, subjects, scores):

    print(student, "-", subject, "-", score)


# Example 4: Lists with different lengths.

numbers = [1, 2, 3, 4]

letters = ["A", "B"]

# zip() stops when the shortest iterable is exhausted.
print("\nDifferent Length Lists:")
print(list(zip(numbers, letters)))


# Expected Output:
# Student Marks:
# [('Rohini', 85), ('Priya', 90), ('Sneha', 95)]
#
# Fruit Prices:
# Apple : 100
# Mango : 80
# Banana : 60
#
# Student Results:
# Rohini - Python - 90
# Priya - Java - 85
# Sneha - SQL - 95
#
# Different Length Lists:
# [(1, 'A'), (2, 'B')]
