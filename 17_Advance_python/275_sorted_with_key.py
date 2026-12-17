
# Program 275: sorted() with key in Python

# Example 1: Sort names based on their length.

names = ["Rohini", "Amit", "Priya", "Sneha"]

# key=len sorts names according to their length.
result = sorted(names, key=len)

print("Names Sorted by Length:", result)


# Example 2: Sort numbers based on their last digit.

numbers = [23, 15, 42, 31, 18]

# lambda extracts the last digit of each number.
result = sorted(numbers, key=lambda number: number % 10)

print("Numbers Sorted by Last Digit:", result)


# Example 3: Sort students based on marks.

students = [
    ("Rohini", 85),
    ("Priya", 95),
    ("Sneha", 75),
    ("Amit", 90)
]

# Sort tuples using the second element (marks).
result = sorted(students, key=lambda student: student[1])

print("Students Sorted by Marks:", result)


# Example 4: Sort students by marks in descending order.

result = sorted(
    students,
    key=lambda student: student[1],
    reverse=True
)

print("Students Sorted by Highest Marks:", result)


# Example 5: Sort words alphabetically without case sensitivity.

words = ["banana", "Apple", "mango", "Cherry"]

# str.lower converts each word to lowercase for comparison.
result = sorted(words, key=str.lower)

print("Case-Insensitive Sorting:", result)


# Expected Output:
# Names Sorted by Length: ['Amit', 'Priya', 'Sneha', 'Rohini']
# Numbers Sorted by Last Digit: [31, 42, 23, 15, 18]
# Students Sorted by Marks: [('Sneha', 75), ('Rohini', 85), ('Amit', 90), ('Priya', 95)]
# Students Sorted by Highest Marks: [('Priya', 95), ('Amit', 90), ('Rohini', 85), ('Sneha', 75)]
# Case-Insensitive Sorting: ['Apple', 'banana', 'Cherry', 'mango']
