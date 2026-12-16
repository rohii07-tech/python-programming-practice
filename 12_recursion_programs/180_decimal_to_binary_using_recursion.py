
# Program 180: Convert Decimal Number to Binary Using Recursion

# Define a recursive function
def decimal_to_binary(number):

    # Base condition:
    # If the number becomes 0, stop recursion
    if number == 0:
        return ""

    # Find the remainder when divided by 2
    # The remainder will always be 0 or 1
    remainder = number % 2

    # Divide the number by 2 using floor division
    quotient = number // 2

    # Recursive call:
    # Convert the quotient into binary first
    # Then append the current remainder
    return decimal_to_binary(quotient) + str(remainder)


# Take a decimal number from the user
number = int(input("Enter a decimal number: "))

# Handle zero separately because the recursive function
# returns an empty string when the input is zero
if number == 0:
    binary = "0"
else:
    # Call the recursive function
    binary = decimal_to_binary(number)

# Display the binary result
print("Binary Number:", binary)


# Expected Output 1:
# Enter a decimal number: 10
# Binary Number: 1010

# Expected Output 2:
# Enter a decimal number: 15
# Binary Number: 1111

# Expected Output 3:
# Enter a decimal number: 0
# Binary Number: 0
