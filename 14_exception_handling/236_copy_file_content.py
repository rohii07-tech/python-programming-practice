
# Program 236: Copy File Content into Another File

# Specify the source file name
source_file = "student.txt"

# Specify the destination file name
destination_file = "student_copy.txt"

# Open the source file in read mode
with open(source_file, "r") as source:

    # Read the complete content from source file
    content = source.read()

# Open the destination file in write mode
with open(destination_file, "w") as destination:

    # Write the copied content into destination file
    destination.write(content)

# Display success message
print("File content copied successfully!")

# Display destination file name
print("Destination file:", destination_file)

# Expected Output:
# File content copied successfully!
# Destination file: student_copy.txt

# Expected content inside student_copy.txt:
# Welcome to Python Programming!
# Student Name: Rohini
# Course: Python
# Topic: File Handling
# Student City: Pune
# Learning: File Handling
