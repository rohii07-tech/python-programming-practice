
# Program 223: Create a Custom Exception

# Create a custom exception class
# Inherit from Python's built-in Exception class
class InvalidAgeError(Exception):
    pass


try:

    # Ask the user to enter their age
    age = int(input("Enter your age: "))

    # Check whether the age is below 18
    if age < 18:

        # Raise our custom exception
        raise InvalidAgeError("Age must be 18 or above.")

    # Display message if age is valid
    print("Your age is:", age)
    print("You are eligible.")

# Handle the custom exception
except InvalidAgeError as e:

    # Display the custom error message
    print("Error:", e)

# Handle invalid integer input
except ValueError:

    print("Error: Please enter a valid integer.")

# Expected Output 1:
# Enter your age: 25
# Your age is: 25
# You are eligible.

# Expected Output 2:
# Enter your age: 15
# Error: Age must be 18 or above.

# Expected Output 3:
# Enter your age: abc
# Error: Please enter a valid integer.
