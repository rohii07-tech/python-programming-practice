
# Program 48: Find First Repeating Character

# Take a string input from the user.
text = input("Enter a string: ")

# Convert the string into lowercase.
text = text.lower()

# Initialize a variable to store the answer.
first_char = ""

# Loop through each character in the string.
for char in text:

    # Ignore spaces and special characters.
    if char.isalnum():

        # Count how many times the character appears.
        count = text.count(char)

        # Check whether the character appears more than once.
        if count > 1:

            # Store the first repeating character.
            first_char = char

            # Stop the loop after finding the first match.
            break

# Display the result.
if first_char != "":
    print("First repeating character:", first_char)
else:
    print("No repeating character found.")

# Expected Output 1:
# Enter a string: programming
# First repeating character: r

# Expected Output 2:
# Enter a string: hello
# First repeating character: l

# Expected Output 3:
# Enter a string: python
# No repeating character found.
