
# Program 231: Count the Number of Words in a File

# Specify the file name
file_name = "student.txt"

# Open the file in read mode
with open(file_name, "r") as file:

    # Read the complete content of the file
    content = file.read()

    # Split the content into individual words
    words = content.split()

    # Count the total number of words
    word_count = len(words)

# Display the total number of words
print("Total number of words:", word_count)

# Expected Output for the following file content:
# Welcome to Python Programming!
# Student Name: Rohini
# Course: Python
# Topic: File Handling
# Student City: Pune
# Learning: File Handling
#
# Expected Output:
# Total number of words: 17
