
# Program 218: Handle TypeError in Python

try:

    # Create an integer variable
    number = 10

    # Create a string variable
    text = "Python"

    # Try to add an integer and a string
    result = number + text

    # Display the result if successful
    print("Result:", result)

# Handle TypeError
except TypeError:

    # Display an error message
    print("Error: Cannot add an integer and a string directly.")

# Expected Output:
# Error: Cannot add an integer and a string directly.
