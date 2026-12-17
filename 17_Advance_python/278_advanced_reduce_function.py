
# Program 278: Advanced reduce() Function in Python

# Import reduce from the functools module.
from functools import reduce


# Example 1: Calculate the sum of all numbers.

numbers = [10, 20, 30, 40, 50]

# Add two values repeatedly to calculate the total.
total = reduce(lambda a, b: a + b, numbers)

print("Sum of Numbers:", total)


# Example 2: Calculate the product of all numbers.

numbers = [1, 2, 3, 4, 5]

# Multiply two values repeatedly.
product = reduce(lambda a, b: a * b, numbers)

print("Product of Numbers:", product)


# Example 3: Find the largest number.

numbers = [25, 80, 45, 100, 60]

# Compare two numbers and keep the larger one.
largest = reduce(lambda a, b: a if a > b else b, numbers)

print("Largest Number:", largest)


# Example 4: Find the smallest number.

numbers = [25, 80, 45, 10, 60]

# Compare two numbers and keep the smaller one.
smallest = reduce(lambda a, b: a if a < b else b, numbers)

print("Smallest Number:", smallest)


# Example 5: Calculate the sum with an initial value.

numbers = [10, 20, 30]

# Start the calculation with an initial value of 100.
total = reduce(lambda a, b: a + b, numbers, 100)

print("Sum with Initial Value:", total)


# Expected Output:
# Sum of Numbers: 150
# Product of Numbers: 120
# Largest Number: 100
# Smallest Number: 10
# Sum with Initial Value: 160
