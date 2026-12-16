
# Program 165: Reverse a Number Using Recursion

# Define a recursive function
def reverse_number(number, reverse=0):

    # Base condition:
    # When number becomes 0, return the reversed number
    if number == 0:
        return reverse

    # Extract the last digit of the number
    digit = number % 10

    # Add the extracted digit to the reversed number
    reverse = reverse * 10 + digit

    # Remove the last digit from the original number
    number = number // 10

    # Recursive call with updated values
    return reverse_number(number, reverse)


# Take input from the user
num = int(input("Enter a number: "))

# Store the sign separately
sign = -1 if num < 0 else 1

# Reverse the absolute value of the number
result = reverse_number(abs(num))

# Restore the original sign
result = result * sign

# Display the reversed number
print("Reversed Number:", result)


# Expected Output:
# Enter a number: 12345
# Reversed Number: 54321
