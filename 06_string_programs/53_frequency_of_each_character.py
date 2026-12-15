
# Program 53: Find Frequency of Each Character

# Take a string input from the user.
text = input("Enter a string: ")

# Convert the string into lowercase.
text = text.lower()

# Create an empty string to track characters already counted.
checked = ""

# Loop through each character in the string.
for char in text:

    # Ignore spaces and special characters.
    if char.isalnum():

        # Check whether the character has already been counted.
        if char not in checked:

            # Count how many times the character appears.
            frequency = text.count(char)

            # Display the character and its frequency.
            print(char, ":", frequency)

            # Add the character to checked.
            checked = checked + char

# Expected Output 1:
# Enter a string: banana
# b : 1
# a : 3
# n : 2

# Expected Output 2:
# Enter a string: hello
# h : 1
# e : 1
# l : 2
# o : 1
