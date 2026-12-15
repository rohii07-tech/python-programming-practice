
# Program 52: Check Whether a String Contains Only Digits

# Take a string input from the user.
text = input("Enter a string: ")

# Initialize a variable to track whether all characters are digits.
is_digit = True

# Check whether the string is empty.
if text == "":
    is_digit = False

else:
    # Loop through each character in the string.
    for char in text:

        # Check whether the current character is a digit.
        if not char.isdigit():

            # If a character is not a digit, update the variable.
            is_digit = False

            # Stop checking further characters.
            break

# Display the result.
if is_digit:
    print("The string contains only digits.")
else:
    print("The string does not contain only digits.")

# Expected Output 1:
# Enter a string: 12345
# The string contains only digits.

# Expected Output 2:
# Enter a string: Python123
# The string does not contain only digits.

# Expected Output 3:
# Enter a string:
# The string does not contain only digits.
