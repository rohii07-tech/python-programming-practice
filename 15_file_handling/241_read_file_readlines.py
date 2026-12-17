
# Program 241: Read All Lines Using readlines()

# Specify the file name
file_name = "readlines_demo.txt"

# Create a file and write multiple lines
with open(file_name, "w") as file:
    file.write("Welcome to Python\n")
    file.write("Learning File Handling\n")
    file.write("Python Programming\n")

# Open the file in read mode
with open(file_name, "r") as file:

    # Read all lines and store them in a list
    lines = file.readlines()

# Display all lines using a for loop
print("File Content:")

for line in lines:

    # Display each line
    print(line, end="")

# Count the total number of lines
print("\nTotal number of lines:", len(lines))

# Expected Output:
# File Content:
# Welcome to Python
# Learning File Handling
# Python Programming
#
# Total number of lines: 3
