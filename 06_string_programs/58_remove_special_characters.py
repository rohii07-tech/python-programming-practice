
# Program 58: Remove Special Characters from a String

# Take a string from the user.
text = input("Enter a string: ")

# Create an empty string to store the result.
result = ""

# Loop through each character in the string.
for char in text:

    # Check whether the character is a letter,
    # a digit, or a whitespace character.
    if char.isalnum() or char.isspace():

        # If the condition is true,
        # add the character to the result.
        result = result + char

# Display the string without special characters.
print("String after removing special characters:", result)

# Expected Output 1:
# Enter a string: Hello@Python#123!
# String after removing special characters: HelloPython123

# Expected Output 2:
# Enter a string: Hello World! Welcome@123
# String after removing special characters: Hello World Welcome123
