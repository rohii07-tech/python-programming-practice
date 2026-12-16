
# Program 155: Use map() with a Function

# Create a list containing numbers
numbers = [1, 2, 3, 4, 5]

# Display the original list
print("Original List:", numbers)


# Define a function to calculate the square of a number
def calculate_square(number):

    # Multiply the number by itself
    return number * number


# Use map() to apply calculate_square() to every list element
# map() processes each number one by one
squared_numbers = map(calculate_square, numbers)

# Convert the map object into a list
result = list(squared_numbers)

# Display the squared numbers
print("Squared Numbers:", result)


# Expected Output:
# Original List: [1, 2, 3, 4, 5]
# Squared Numbers: [1, 4, 9, 16, 25]
