
# Program 168: Check Palindrome Number Using Recursion

# Define a recursive function to reverse a number
def reverse_number(number, reverse=0):

    # Base condition:
    # Stop when all digits have been processed
    if number == 0:
        return reverse

    # Extract the last digit
    digit = number % 10

    # Add the digit to the reversed number
    reverse = reverse * 10 + digit

    # Remove the last digit
    number = number // 10

    # Call the same function recursively
    return reverse_number(number, reverse)


# Take input from the user
num = int(input("Enter a number: "))

# Negative numbers are not considered palindromes here
if num < 0:
    print("Not a Palindrome Number.")

else:
    # Reverse the original number
    reversed_num = reverse_number(num)

    # Compare original and reversed numbers
    if num == reversed_num:
        print("Palindrome Number.")
    else:
        print("Not a Palindrome Number.")


# Expected Output 1:
# Enter a number: 121
# Palindrome Number.

# Expected Output 2:
# Enter a number: 123
# Not a Palindrome Number.
