
# Program 46: Remove Duplicate Characters from a String

# Take a string input from the user.
text = input("Enter a string: ")

# Create an empty string to store the final result.
result = ""

# Loop through each character in the original string.
for char in text:

    # Check whether the character is not already in result.
    if char not in result:

        # Add the character only if it is not present.
        result = result + char

# Display the string without duplicate characters.
print("String after removing duplicates:", result)

# Expected Output 1:
# Enter a string: programming
# String after removing duplicates: progamin

# Expected Output 2:
# Enter a string: banana
# String after removing duplicates: ban

# Expected Output 3:
# Enter a string: hello
# String after removing duplicates: helo
