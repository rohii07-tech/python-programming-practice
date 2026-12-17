
# Program 265: Generator with yield in Python

# Example 1: Create a generator function.
def generate_numbers():

    # Generate numbers from 1 to 5.
    for i in range(1, 6):

        # yield returns one value and pauses the function.
        yield i


# Call the generator function.
numbers = generate_numbers()

print("Generated Numbers:")

# The for loop requests values one at a time.
for number in numbers:
    print(number)


# Example 2: Generate square numbers.
def generate_squares():

    # Loop through numbers from 1 to 5.
    for i in range(1, 6):

        # Generate the square of each number.
        yield i * i


squares = generate_squares()

print("Square Numbers:")

# Retrieve and display generated square values.
for square in squares:
    print(square)


# Expected Output:
# Generated Numbers:
# 1
# 2
# 3
# 4
# 5
# Square Numbers:
# 1
# 4
# 9
# 16
# 25
