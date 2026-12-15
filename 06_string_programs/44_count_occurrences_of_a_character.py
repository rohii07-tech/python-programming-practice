
# Program 44: Count Occurrences of a Character

# Take a string input from the user.
text = input("Enter a string: ")

# Take the character whose occurrence needs to be counted.
target = input("Enter a character to count: ")

# Initialize the counter.
count = 0

# Check whether the user entered exactly one character.
if len(target) != 1:
    print("Please enter exactly one character.")

else:
    # Loop through each character in the string.
    for char in text:

        # Compare the current character with the target.
        if char == target:

            # Increase the counter when both characters match.
            count = count + 1

    # Display the total occurrences.
    print("Occurrences of", target, ":", count)

# Expected Output:
# Enter a string: programming
# Enter a character to count: g
# Occurrences of g : 2
