
# Program 43: Remove Spaces from a String

# Take a string input from the user.
text = input("Enter a string: ")

# Initialize an empty string to store the result.
result = ""

# Loop through each character in the original string.
for char in text:

    # Check whether the character is not a space.
    if not char.isspace():

        # Add the character to the result.
        result = result + char

# Display the string without spaces.
print("String without spaces:", result)

# Expected Output 1:
# Enter a string: Python is easy
# String without spaces: Pythoniseasy

# Expected Output 2:
# Enter a string: Hello World Python
# String without spaces: HelloWorldPython
