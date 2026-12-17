
# Program 264: Generator Basics in Python

# Example 1: Create a generator expression
# Parentheses () are used instead of square brackets [].
# It generates numbers one at a time from 1 to 5.

numbers = (i for i in range(1, 6))

# next() retrieves the next available value from the generator.
print("First Number:", next(numbers))
print("Second Number:", next(numbers))
print("Third Number:", next(numbers))

# The first three values are already consumed.
# list() retrieves all the remaining values.
remaining_numbers = list(numbers)

print("Remaining Numbers:", remaining_numbers)


# Example 2: Create a generator for square numbers.
# Each value is calculated only when requested.

squares = (i * i for i in range(1, 6))

print("Square Numbers:")

# The for loop retrieves values one by one.
for square in squares:
    print(square)


# Expected Output:
# First Number: 1
# Second Number: 2
# Third Number: 3
# Remaining Numbers: [4, 5]
# Square Numbers:
# 1
# 4
# 9
# 16
# 25
