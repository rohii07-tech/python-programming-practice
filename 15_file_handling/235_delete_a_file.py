
# Program 235: Delete a File in Python

# Import the os module
import os

# Specify the file name
file_name = "student_details.txt"

# Check whether the file exists
if os.path.exists(file_name):

    # Delete the file
    os.remove(file_name)

    # Display success message
    print("File deleted successfully!")

else:

    # Display message if the file does not exist
    print("File does not exist!")

# Expected Output (if student_details.txt exists):
# File deleted successfully!

# Expected Output (if student_details.txt does not exist):
# File does not exist!
