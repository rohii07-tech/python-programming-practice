
# Program 227: Read a File in Python

# Specify the file name
file_name = "student.txt"

# Open the file in read mode
with open(file_name, "r") as file:

    # Read the complete content of the file
    content = file.read()

    # Display the file content
    print("File Content:")
    print(content)

# The with block automatically closes the file

# Expected Output:
# File Content:
# Welcome to Python Programming!
# Student Name: Rohini
# Course: Python
# Topic: File Handling
