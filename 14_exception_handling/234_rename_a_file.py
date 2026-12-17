
# Program 234: Rename a File in Python

# Import the os module
import os

# Specify the original file name
old_file = "student.txt"

# Specify the new file name
new_file = "student_details.txt"

# Check whether the original file exists
if os.path.exists(old_file):

    # Rename the file
    os.rename(old_file, new_file)

    # Display success message
    print("File renamed successfully!")

    # Display the new file name
    print("New file name:", new_file)

else:

    # Display message if the file does not exist
    print("Original file does not exist!")

# Expected Output (if student.txt exists):
# File renamed successfully!
# New file name: student_details.txt

# Expected Output (if student.txt does not exist):
# Original file does not exist!
