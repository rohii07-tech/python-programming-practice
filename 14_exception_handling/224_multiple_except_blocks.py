
# Program 224: Use Multiple except Blocks

# Create a list of numbers
numbers = [10, 20, 30, 40, 50]

try:

    # Take the first number from the user
    num1 = int(input("Enter first number: "))

    # Take the second number from the user
    num2 = int(input("Enter second number: "))

    # Perform division
    result = num1 / num2

    # Display division result
    print("Division Result:", result)

    # Ask the user to enter a list index
    index = int(input("Enter list index: "))

    # Access the list element
    element = numbers[index]

    # Display the selected element
    print("List Element:", element)

# Handle invalid number input
except ValueError:

    print("Error: Please enter valid integers.")

# Handle division by zero
except ZeroDivisionError:

    print("Error: Cannot divide by zero.")

# Handle invalid list index
except IndexError:

    print("Error: List index is out of range.")

# Expected Output 1:
# Enter first number: 20
# Enter second number: 5
# Division Result: 4.0
# Enter list index: 2
# List Element: 30

# Expected Output 2:
# Enter first number: 20
# Enter second number: 0
# Error: Cannot divide by zero.

# Expected Output 3:
# Enter first number: abc
# Error: Please enter valid integers.

# Expected Output 4:
# Enter first number: 20
# Enter second number: 5
# Division Result: 4.0
# Enter list index: 10
# Error: List index is out of range.
