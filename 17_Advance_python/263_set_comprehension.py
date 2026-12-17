
# Program 263: Set Comprehension in Python

# Example 1: Create a set of numbers from 1 to 5
numbers = {i for i in range(1, 6)}

print("Numbers:", numbers)


# Example 2: Create a set of square numbers
squares = {i * i for i in range(1, 6)}

print("Squares:", squares)


# Example 3: Create a set of even numbers
even_numbers = {
    i for i in range(1, 11)
    if i % 2 == 0
}

print("Even Numbers:", even_numbers)


# Example 4: Remove duplicate numbers using set comprehension
values = [10, 20, 10, 30, 20, 40, 30]

unique_values = {i for i in values}

print("Unique Values:", unique_values)


# Example 5: Convert names into uppercase
names = ["rohinI", "priya", "sneha"]

uppercase_names = {name.upper() for name in names}

print("Uppercase Names:", uppercase_names)


# Expected Output (set order may vary):
# Numbers: {1, 2, 3, 4, 5}
# Squares: {1, 4, 9, 16, 25}
# Even Numbers: {2, 4, 6, 8, 10}
# Unique Values: {10, 20, 30, 40}
# Uppercase Names: {'ROHINI', 'PRIYA', 'SNEHA'}
