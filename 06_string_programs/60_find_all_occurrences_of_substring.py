
# Program 60: Find All Occurrences of a Substring

# Take the main string from the user.
text = input("Enter the main string: ")

# Take the substring to search for.
substring = input("Enter the substring: ")

# Create a list to store the positions.
positions = []

# Check whether the substring is empty.
if substring == "":
    print("Please enter a non-empty substring.")

else:
    # Loop through every possible starting position.
    # len(text) - len(substring) gives the last valid position.
    for i in range(len(text) - len(substring) + 1):

        # Get a portion of the string with the same
        # length as the substring.
        current = text[i:i + len(substring)]

        # Compare the current portion with the substring.
        if current == substring:

            # Store the matching starting position.
            positions.append(i)

    # Check whether any occurrence was found.
    if len(positions) > 0:
        print("Substring found at positions:", positions)
        print("Total occurrences:", len(positions))

    else:
        print("Substring not found.")

# Expected Output 1:
# Enter the main string: banana
# Enter the substring: ana
# Substring found at positions: [1, 3]
# Total occurrences: 2

# Expected Output 2:
# Enter the main string: programming
# Enter the substring: xyz
# Substring not found.
