
# Program 270: Context Manager Basics in Python

# Example 1: Open and write to a file using with.

# The with statement opens the file safely.
with open("sample.txt", "w") as file:

    # Write content into the file.
    file.write("Welcome to Python Context Managers!")

    # Display a success message.
    print("File written successfully.")


# After the with block, the file is automatically closed.


# Example 2: Read the contents of the file.

with open("sample.txt", "r") as file:

    # Read the complete file content.
    content = file.read()

    # Display the file content.
    print("File Content:", content)


# Check whether the file is closed.
print("Is File Closed:", file.closed)


# Expected Output:
# File written successfully.
# File Content: Welcome to Python Context Managers!
# Is File Closed: True
