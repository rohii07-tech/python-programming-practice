
# Program 222: Raise an Exception Using raise

try:

    # Ask the user to enter their age
    age = int(input("Enter your age: "))

    # Check whether age is negative
    if age < 0:

        # Manually raise a ValueError
        raise ValueError("Age cannot be negative.")

    # Display age if the condition is valid
    print("Your age is:", age)

    # Display success message
    print("Age entered successfully!")

# Handle ValueError
except ValueError as e:

    # Display the exception message
    print("Error:", e)

# Expected Output 1:
# Enter your age: 25
# Your age is: 25
# Age entered successfully!

# Expected Output 2:
# Enter your age: -5
# Error: Age cannot be negative.

# Expected Output 3:
# Enter your age: abc
# Error: invalid literal for int() with base 10: 'abc'
