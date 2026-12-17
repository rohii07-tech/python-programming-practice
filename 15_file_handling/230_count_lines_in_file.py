
# Program 230: Count the Number of Lines in a File

# Specify the file name
file_name = "student.txt"

# Initialize line counter to 0
line_count = 0

# Open the file in read mode
with open(file_name, "r") as file:

    # Read the file one line at a time
    for line in file:

        # Increase the counter for every line
        line_count += 1

# Display the total number of lines
print("Total number of lines:", line_count)

# Expected Output:
# Total number of lines: 6
