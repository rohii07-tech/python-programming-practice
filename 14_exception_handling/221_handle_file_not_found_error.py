
# Program 221: Handle FileNotFoundError in Python

try:

    # Specify the file name
    file_name = "student.txt"

    # Open the file in read mode
    file = open(file_name, "r")

    # Read the content of the file
    content = file.read()

    # Display the file content
    print("File Content:")
    print(content)

    # Close the file
    file.close()

# Handle FileNotFoundError
except FileNotFoundError:

    # Display an error message
    print("Error: The requested file was not found.")

# Expected Output 1 (if file exists):
# File Content:
# Welcome to Python Programming!

# Expected Output 2 (if file does not exist):
# Error: The requested file was not found.
