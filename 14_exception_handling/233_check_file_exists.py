  
# Program 233: Check Whether a File Exists

# Import the os module
import os

# Specify the file name
file_name = "student.txt"

# Check whether the file exists
if os.path.exists(file_name):

    # Display message if the file exists
    print("File exists:", file_name)

else:

    # Display message if the file does not exist
    print("File does not exist:", file_name)

# Expected Output (if student.txt exists):
# File exists: student.txt

# Expected Output (if student.txt does not exist):
# File does not exist: student.txt
