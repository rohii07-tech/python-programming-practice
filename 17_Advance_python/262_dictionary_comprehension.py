
# Program 262: Dictionary Comprehension in Python

# Example 1: Create a dictionary of numbers and their squares

squares = {i: i * i for i in range(1, 6)}

print("Squares:", squares)


# Example 2: Create a dictionary of numbers and their cubes

cubes = {i: i ** 3 for i in range(1, 6)}

print("Cubes:", cubes)


# Example 3: Create a dictionary of even numbers

even_numbers = {
    i: i * i
    for i in range(1, 11)
    if i % 2 == 0
}

print("Even Number Squares:", even_numbers)


# Example 4: Convert student names into uppercase

students = {
    1: "Rohini",
    2: "Priya",
    3: "Sneha"
}

uppercase_students = {
    key: value.upper()
    for key, value in students.items()
}

print("Uppercase Students:", uppercase_students)


# Example 5: Create a dictionary from two lists

names = ["Rohini", "Priya", "Sneha"]
marks = [85, 90, 95]

student_marks = {
    names[i]: marks[i]
    for i in range(len(names))
}

print("Student Marks:", student_marks)


# Expected Output:
# Squares: {1: 1, 2: 4, 3: 9, 4: 16, 5: 25}
# Cubes: {1: 1, 2: 8, 3: 27, 4: 64, 5: 125}
# Even Number Squares: {2: 4, 4: 16, 6: 36, 8: 64, 10: 100}
# Uppercase Students: {1: 'ROHINI', 2: 'PRIYA', 3: 'SNEHA'}
# Student Marks: {'Rohini': 85, 'Priya': 90, 'Sneha': 95}
