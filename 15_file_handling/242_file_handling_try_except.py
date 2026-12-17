
# Program 242: Handle File Operations Using try-except

# Specify the file name
file_name = "student.txt"

# Use try block to perform file operation
try:

    # Open the file in read mode
    with open(file_name, "r") as file:

        # Read the complete file content
        content = file.read()

        # Display the file content
        print("File Content:")
        print(content)

# Handle error if the file does not exist
except FileNotFoundError:

    # Display error message
    print("Error: File does not exist!")

# Handle other file-related errors
except PermissionError:

    # Display permission error message
    print("Error: Permission denied!")

# Expected Output (if file exists):
# File Content:
# Welcome to Python Programming!
# Student Name: Rohini
# Course: Python

# Expected Output (if file does not exist):
# Error: File does not exist!

# Expected Output (if permission is denied):
# Error: Permission denied!
