
# Program 215: Using finally Block

try:

    # Take two numbers from the user
    num1 = int(input("Enter first number: "))
    num2 = int(input("Enter second number: "))

    # Perform division
    result = num1 / num2

    # Display the result
    print("Division Result:", result)

# Handle division by zero
except ZeroDivisionError:

    # Display error message
    print("Error: Cannot divide by zero.")

# This block always executes
finally:

    # Display completion message
    print("Program execution completed.")

# Expected Output 1:
# Enter first number: 20
# Enter second number: 5
# Division Result: 4.0
# Program execution completed.

# Expected Output 2:
# Enter first number: 20
# Enter second number: 0
# Error: Cannot divide by zero.
# Program execution completed.
