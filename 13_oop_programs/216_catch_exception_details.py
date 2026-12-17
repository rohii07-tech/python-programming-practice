
# Program 216: Catch Exception Details Using Exception

try:

    # Take the first number from the user
    num1 = int(input("Enter first number: "))

    # Take the second number from the user
    num2 = int(input("Enter second number: "))

    # Perform division
    result = num1 / num2

    # Display the result
    print("Division Result:", result)

# Catch the exception and store its details in e
except Exception as e:

    # Display the actual error message
    print("An error occurred:", e)

# Expected Output 1:
# Enter first number: 20
# Enter second number: 5
# Division Result: 4.0

# Expected Output 2:
# Enter first number: 20
# Enter second number: 0
# An error occurred: division by zero

# Expected Output 3:
# Enter first number: abc
# An error occurred: invalid literal for int() with base 10: 'abc'
