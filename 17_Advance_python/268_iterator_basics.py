
# Program 268: Iterator Basics in Python

# Example 1: Create an iterator from a list.

numbers = [10, 20, 30, 40, 50]

# Convert the list into an iterator using iter().
number_iterator = iter(numbers)

# Retrieve values one at a time using next().
print("First Value:", next(number_iterator))
print("Second Value:", next(number_iterator))
print("Third Value:", next(number_iterator))
print("Fourth Value:", next(number_iterator))
print("Fifth Value:", next(number_iterator))


# Example 2: Create an iterator from a string.

name = "Python"

# Convert the string into an iterator.
name_iterator = iter(name)

print("Characters:")

# Retrieve each character one at a time.
for character in name_iterator:
    print(character)


# Example 3: Use an iterator with a tuple.

fruits = ("Apple", "Mango", "Banana")

# Convert the tuple into an iterator.
fruit_iterator = iter(fruits)

print("Fruits:")

# Retrieve each fruit using next().
print(next(fruit_iterator))
print(next(fruit_iterator))
print(next(fruit_iterator))


# Expected Output:
# First Value: 10
# Second Value: 20
# Third Value: 30
# Fourth Value: 40
# Fifth Value: 50
# Characters:
# P
# y
# t
# h
# o
# n
# Fruits:
# Apple
# Mango
# Banana
