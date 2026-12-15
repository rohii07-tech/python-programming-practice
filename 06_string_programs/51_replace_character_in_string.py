
# Program 51: Replace a Character in a String

# Take a string input from the user.
text = input("Enter a string: ")

# Ask which character should be replaced.
old_char = input("Enter the character to replace: ")

# Ask for the new character.
new_char = input("Enter the new character: ")

# Check whether exactly one character was entered in each field.
if len(old_char) != 1 or len(new_char) != 1:
    print("Please enter exactly one character in both fields.")

else:
    # Replace all occurrences of the old character.
    # replace() returns a new string; it does not modify the original.
    result = text.replace(old_char, new_char)

    # Display the updated string.
    print("Updated string:", result)

# Expected Output:
# Enter a string: banana
# Enter the character to replace: a
# Enter the new character: o
# Updated string: bonono
