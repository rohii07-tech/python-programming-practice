
# Program 238: Work with File Pointer Using tell()

# Specify the file name
file_name = "pointer_demo.txt"

# Create a file and write content
with open(file_name, "w") as file:
    file.write("Hello Python Programming")

# Open the file in read mode
with open(file_name, "r") as file:

    # Check the initial file pointer position
    print("Initial position:", file.tell())

    # Read the first 5 characters
    data = file.read(5)

    # Display the read content
    print("Read content:", data)

    # Check the updated file pointer position
    print("Current position:", file.tell())

# Expected Output:
# Initial position: 0
# Read content: Hello
# Current position: 5
