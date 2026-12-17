
# Program 261: List Comprehension in Python

# Example 1: Create a list of numbers from 1 to 5

numbers = [i for i in range(1, 6)]

print("Numbers:", numbers)

# Example 2: Create a list of squares

squares = [i * i for i in range(1, 6)]

print("Squares:", squares)

# Example 3: Create a list of even numbers

even_numbers = [i for i in range(1, 11) if i % 2 == 0]

print("Even Numbers:", even_numbers)

# Example 4: Create a list of odd numbers

odd_numbers = [i for i in range(1, 11) if i % 2 != 0]

print("Odd Numbers:", odd_numbers)

# Example 5: Convert words into uppercase

fruits = ["apple", "mango", "banana"]

uppercase_fruits = [fruit.upper() for fruit in fruits]

print("Uppercase Fruits:", uppercase_fruits)


# Expected Output:
# Numbers: [1, 2, 3, 4, 5]
# Squares: [1, 4, 9, 16, 25]
# Even Numbers: [2, 4, 6, 8, 10]
# Odd Numbers: [1, 3, 5, 7, 9]
# Uppercase Fruits: ['APPLE', 'MANGO', 'BANANA']
