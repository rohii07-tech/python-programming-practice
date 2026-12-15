
# Program 39: Check Palindrome String

# Take a string input from the user.
text = input("Enter a string: ")

# Convert the string into lowercase.
# This avoids differences between uppercase and lowercase letters.
text = text.lower()

# Reverse the string using slicing.
# [::-1] reads the string from right to left.
reversed_text = text[::-1]

# Compare the original string with the reversed string.
if text == reversed_text:
    print("The string is a palindrome.")
else:
    print("The string is not a palindrome.")

# Expected Output 1:
# Enter a string: Madam
# The string is a palindrome.

# Expected Output 2:
# Enter a string: Python
# The string is not a palindrome.
