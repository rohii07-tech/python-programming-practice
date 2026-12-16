
# Program 166: Find Sum of Digits Using Recursion

# Define a recursive function
def sum_of_digits(number):

    # Base condition:
    # If number becomes 0, return 0
    if number == 0:
        return 0

    # Extract the last digit using modulus
    digit = number % 10

    # Remove the last digit using floor division
    remaining_number = number // 10

    # Recursive call:
    # Add the last digit to the sum of remaining digits
    return digit + sum_of_digits(remaining_number)


# Take input from the user
num = int(input("Enter a number: "))

# Use absolute value to handle negative numbers
result = sum_of_digits(abs(num))

# Display the sum of digits
print("Sum of Digits:", result)


# Expected Output:
# Enter a number: 12345
# Sum of Digits: 15
