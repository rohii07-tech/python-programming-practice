
# Program 237: Read and Write Binary Files

# Specify the source image file
source_file = "photo.jpg"

# Specify the destination image file
destination_file = "photo_copy.jpg"

# Open the source file in binary read mode
with open(source_file, "rb") as source:

    # Read binary data from the source file
    binary_data = source.read()

# Open the destination file in binary write mode
with open(destination_file, "wb") as destination:

    # Write binary data into the destination file
    destination.write(binary_data)

# Display success message
print("Binary file copied successfully!")

# Display destination file name
print("Destination file:", destination_file)

# Expected Output (if photo.jpg exists):
# Binary file copied successfully!
# Destination file: photo_copy.jpg

# Result:
# photo_copy.jpg contains the same binary data as photo.jpg
