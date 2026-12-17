
# Program 213: Handle Multiple Exceptions

try:

    # Take input from the user
    # int() converts the entered values into integers
    num1 = int(input("Enter first number: "))
    num2 = int(input("Enter second number: "))

    # Perform division
    result = num1 / num2

    # Display the result
    print("Division Result:", result)

# Handle invalid input
except ValueError:

    # This block executes if the user enters text
    # instead of a valid integer
    print("Error: Please enter valid numbers.")

# Handle division by zero
except ZeroDivisionError:

    # This block executes if the second number is zero
    print("Error: Cannot divide by zero.")

# Expected Output 1:
# Enter first number: 20
# Enter second number: 5
# Division Result: 4.0

# Expected Output 2:
# Enter first number: abc
# Error: Please enter valid numbers.

# Expected Output 3:
# Enter first number: 20
# Enter second number: 0
# Error: Cannot divide by zero.
