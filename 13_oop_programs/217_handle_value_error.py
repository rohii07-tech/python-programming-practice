
# Program 217: Handle ValueError in Python

try:

    # Ask the user to enter a number
    user_input = input("Enter a number: ")

    # Convert the input string into an integer
    number = int(user_input)

    # Display the converted number
    print("You entered:", number)

    # Display the square of the number
    print("Square:", number * number)

# Handle ValueError if conversion fails
except ValueError:

    # Display an error message
    print("Error: Please enter a valid integer.")

# Expected Output 1:
# Enter a number: 10
# You entered: 10
# Square: 100

# Expected Output 2:
# Enter a number: hello
# Error: Please enter a valid integer.

# Expected Output 3:
# Enter a number: 12.5
# Error: Please enter a valid integer.
