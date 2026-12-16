
# Program 152: Use a Function Inside Another Function

# Define the first function to calculate the square of a number
def calculate_square(number):

    # Multiply the number by itself
    square = number * number

    # Return the square
    return square


# Define the second function to calculate the cube of a number
def calculate_cube(number):

    # Call calculate_square() inside calculate_cube()
    # This calculates the square of the given number
    square = calculate_square(number)

    # Multiply the square by the original number to get the cube
    cube = square * number

    # Return the cube
    return cube


# Store a number
num = 5

# Call the first function
square_result = calculate_square(num)

# Call the second function
# calculate_cube() internally calls calculate_square()
cube_result = calculate_cube(num)

# Display the results
print("Number:", num)
print("Square:", square_result)
print("Cube:", cube_result)

# Expected Output:
# Number: 5
# Square: 25
# Cube: 125
