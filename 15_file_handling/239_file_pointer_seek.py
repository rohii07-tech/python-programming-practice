
# Program 239: Change File Pointer Position Using seek()

# Specify the file name
file_name = "seek_demo.txt"

# Create a file and write content
with open(file_name, "w") as file:
    file.write("Hello Python Programming")

# Open the file in read mode
with open(file_name, "r") as file:

    # Display the initial file pointer position
    print("Initial position:", file.tell())

    # Move the file pointer to position 6
    file.seek(6)

    # Display the updated file pointer position
    print("Position after seek:", file.tell())

    # Read the content from the current position
    data = file.read()

    # Display the remaining content
    print("Remaining content:", data)

# Expected Output:
# Initial position: 0
# Position after seek: 6
# Remaining content: Python Programming
