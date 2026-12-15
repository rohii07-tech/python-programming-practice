# Program 105: Find the Length of a Set

# Create a set with some numbers
# Duplicate value 30 is intentionally included
numbers = {10, 20, 30, 40, 30, 50}

# Display the original set
print("Set Elements:", numbers)

# Find the total number of elements using len()
# Sets automatically remove duplicate values
total_elements = len(numbers)

# Display the length of the set
print("Total Elements:", total_elements)

# Expected Output (element order may vary):
# Set Elements: {10, 20, 30, 40, 50}
# Total Elements: 5
