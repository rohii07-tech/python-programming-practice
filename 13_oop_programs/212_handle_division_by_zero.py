
# Program 212: Handle Division by Zero

# Take the first number from the user
num1 = float(input("Enter first number: "))

# Take the second number from the user
num2 = float(input("Enter second number: "))

# Try to perform division
try:

    # Divide the first number by the second number
    result = num1 / num2

    # Display the result if division succeeds
    print("Division Result:", result)

# Handle division by zero exception
except ZeroDivisionError:

    # Display a friendly error message
    print("Error: Division by zero is not allowed.")

# Expected Output 1:
# Enter first number: 50
# Enter second number: 10
# Division Result: 5.0

# Expected Output 2:
# Enter first number: 50
# Enter second number: 0
# Error: Division by zero is not allowed.
