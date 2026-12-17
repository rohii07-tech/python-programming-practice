
# Program 214: Using else with Exception Handling

try:

    # Take two numbers from the user
    num1 = int(input("Enter first number: "))
    num2 = int(input("Enter second number: "))

    # Perform division
    result = num1 / num2

# Handle division by zero error
except ZeroDivisionError:

    # Display error message
    print("Error: Cannot divide by zero.")

# Execute else only when no exception occurs
else:

    # Display the division result
    print("Division Result:", result)

    # Display success message
    print("Division completed successfully!")

# Expected Output 1:
# Enter first number: 20
# Enter second number: 5
# Division Result: 4.0
# Division completed successfully!

# Expected Output 2:
# Enter first number: 20
# Enter second number: 0
# Error: Cannot divide by zero.
