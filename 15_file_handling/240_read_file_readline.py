
# Program 240: Read a File Using readline()

# Specify the file name
file_name = "readline_demo.txt"

# Create a file and write multiple lines
with open(file_name, "w") as file:
    file.write("Welcome to Python\n")
    file.write("Learning File Handling\n")
    file.write("Python Programming\n")

# Open the file in read mode
with open(file_name, "r") as file:

    # Read the first line
    line1 = file.readline()

    # Read the second line
    line2 = file.readline()

    # Read the third line
    line3 = file.readline()

    # Display all three lines
    print("First line:", line1, end="")
    print("Second line:", line2, end="")
    print("Third line:", line3, end="")

# Expected Output:
# First line: Welcome to Python
# Second line: Learning File Handling
# Third line: Python Programming
