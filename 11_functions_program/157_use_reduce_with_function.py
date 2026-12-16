
# Program 157: Use reduce() with a Function

# Import reduce from functools module
from functools import reduce

# Create a list of numbers
numbers = [10, 20, 30, 40, 50]

# Display the original list
print("Original List:", numbers)


# Define a function to add two numbers
def add_numbers(a, b):

    # Return the sum of two numbers
    return a + b


# Use reduce() to add all numbers
# First: 10 + 20 = 30
# Second: 30 + 30 = 60
# Third: 60 + 40 = 100
# Fourth: 100 + 50 = 150
total = reduce(add_numbers, numbers)

# Display the final sum
print("Sum of All Numbers:", total)


# Expected Output:
# Original List: [10, 20, 30, 40, 50]
# Sum of All Numbers: 150
