
# Program 228: Append Content to a File

# Specify the file name
file_name = "student.txt"

# Open the file in append mode
# Existing content will not be deleted
with open(file_name, "a") as file:

    # Append new content at the end of the file
    file.write("Student City: Pune\n")

    # Append another line
    file.write("Learning: File Handling\n")

# The with block automatically closes the file

# Display success message
print("Content appended successfully!")

# Expected Output:
# Content appended successfully!

# Updated content inside student.txt:
# Welcome to Python Programming!
# Student Name: Rohini
# Course: Python
# Topic: File Handling
# Student City: Pune
# Learning: File Handling
