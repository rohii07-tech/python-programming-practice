
# Program 211: Basic Exception Handling Using try-except

# Ask the user to enter the first number
num1 = int(input("Enter first number: "))

# Ask the user to enter the second number
num2 = int(input("Enter second number: "))

# Put risky code inside the try block
try:

    # Divide the first number by the second number
    result = num1 / num2

    # Display the division result
    print("Division Result:", result)

# Handle division by zero error
except ZeroDivisionError:

    # Display an error message
    print("Error: Cannot divide a number by zero")


# Expected Output 1:
# Enter first number: 20
# Enter second number: 5
# Division Result: 4.0

# Expected Output 2:
# Enter first number: 20
# Enter second number: 0
# Error: Cannot divide a number by zero
