
# Program 41: Count Characters in a String

# Take a string input from the user.
text = input("Enter a string: ")

# Initialize a variable to count characters.
count = 0

# Loop through each character in the string.
for char in text:

    # Increase the count by 1 for every character.
    count = count + 1

# Display the total number of characters.
print("Total characters:", count)

# Expected Output 1:
# Enter a string: Python
# Total characters: 6

# Expected Output 2:
# Enter a string: Hello World
# Total characters: 11
