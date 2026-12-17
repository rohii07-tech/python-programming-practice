
# Program 277: Advanced filter() Function in Python

# Example 1: Filter even numbers.

numbers = [10, 15, 20, 25, 30, 35]

# Check whether each number is divisible by 2.
even_numbers = filter(lambda number: number % 2 == 0, numbers)

print("Even Numbers:", list(even_numbers))


# Example 2: Filter odd numbers.

numbers = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]

# Keep numbers that are not divisible by 2.
odd_numbers = filter(lambda number: number % 2 != 0, numbers)

print("Odd Numbers:", list(odd_numbers))


# Example 3: Filter students who passed.

students = [
    ("Rohini", 85),
    ("Priya", 30),
    ("Sneha", 95),
    ("Amit", 25)
]

# Keep students who scored at least 35 marks.
passed_students = filter(lambda student: student[1] >= 35, students)

print("Passed Students:", list(passed_students))


# Example 4: Filter names starting with A.

names = ["Amit", "Rohini", "Anita", "Priya", "Akash"]

# Keep names that start with the letter A.
a_names = filter(lambda name: name.startswith("A"), names)

print("Names Starting with A:", list(a_names))


# Example 5: Filter positive numbers.

numbers = [-10, 20, -5, 30, 0, 40]

# Keep only numbers greater than zero.
positive_numbers = filter(lambda number: number > 0, numbers)

print("Positive Numbers:", list(positive_numbers))


# Expected Output:
# Even Numbers: [10, 20, 30]
# Odd Numbers: [1, 3, 5, 7, 9]
# Passed Students: [('Rohini', 85), ('Sneha', 95)]
# Names Starting with A: ['Amit', 'Anita', 'Akash']
# Positive Numbers: [20, 30, 40]
