
# Program 47: Find First Non-Repeating Character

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

        # Check whether the character appears only once.
        if count == 1:

            # Store the first non-repeating character.
            first_char = char

            # Stop the loop after finding the first match.
            break

# Display the result.
if first_char != "":
    print("First non-repeating character:", first_char)
else:
    print("No non-repeating character found.")

# Expected Output 1:
# Enter a string: swiss
# First non-repeating character: w

# Expected Output 2:
# Enter a string: programming
# First non-repeating character: p

# Expected Output 3:
# Enter a string: aabbcc
# No non-repeating character found.
