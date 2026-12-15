
# Program 45: Find Duplicate Characters in a String

# Take a string input from the user.
text = input("Enter a string: ")

# Convert the string into lowercase.
text = text.lower()

# Create an empty string to store characters already checked.
checked = ""

# Create an empty string to store duplicate characters.
duplicates = ""

# Loop through each character in the string.
for char in text:

    # Ignore spaces and special characters.
    if char.isalnum():

        # Check whether the character was already checked.
        if char in checked:

            # Add it to duplicates only once.
            if char not in duplicates:
                duplicates = duplicates + char

        else:
            # Store the character as checked.
            checked = checked + char

# Display the duplicate characters.
if duplicates == "":
    print("No duplicate characters found.")
else:
    print("Duplicate characters:", duplicates)

# Expected Output 1:
# Enter a string: programming
# Duplicate characters: rgm

# Expected Output 2:
# Enter a string: hello
# Duplicate characters: l

# Expected Output 3:
# Enter a string: python
# No duplicate characters found.
