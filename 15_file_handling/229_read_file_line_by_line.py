
# Program 229: Read a File Line by Line

# Specify the file name
file_name = "student.txt"

# Open the file in read mode
with open(file_name, "r") as file:

    # Initialize line counter
    line_number = 1

    # Read the file one line at a time
    for line in file:

        # Display the line number and content
        print("Line", line_number, ":", line, end="")

        # Increase the line counter by 1
        line_number += 1

# The with block automatically closes the file

# Expected Output:
# Line 1 : Welcome to Python Programming!
# Line 2 : Student Name: Rohini
# Line 3 : Course: Python
# Line 4 : Topic: File Handling
# Line 5 : Student City: Pune
# Line 6 : Learning: File Handling
