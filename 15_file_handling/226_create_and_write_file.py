
# Program 226: Create and Write to a File

# Specify the file name
file_name = "student.txt"

# Open the file in write mode
# If the file does not exist, Python creates it
# If the file already exists, its old content is overwritten
with open(file_name, "w") as file:

    # Write content into the file
    file.write("Welcome to Python Programming!\n")

    # Write student details into the file
    file.write("Student Name: Rohini\n")
    file.write("Course: Python\n")
    file.write("Topic: File Handling\n")

# The with block automatically closes the file

# Display success message
print("File created and written successfully!")

# Expected Output:
# File created and written successfully!

# Content inside student.txt:
# Welcome to Python Programming!
# Student Name: Rohini
# Course: Python
# Topic: File Handling
