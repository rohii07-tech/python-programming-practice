
# Program 232: Count the Number of Characters in a File

# Specify the file name
file_name = "student.txt"

# Open the file in read mode
with open(file_name, "r") as file:

    # Read the complete content of the file
    content = file.read()

    # Count the total number of characters
    character_count = len(content)

# Display the total number of characters
print("Total number of characters:", character_count)

# Expected Output for this exact file content:
# Welcome to Python Programming!
# Student Name: Rohini
# Course: Python
# Topic: File Handling
# Student City: Pune
# Learning: File Handling
#
# Total number of characters: 125
