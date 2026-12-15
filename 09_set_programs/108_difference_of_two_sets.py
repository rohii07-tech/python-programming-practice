# Program 108: Find the Difference of Two Sets

# Create the first set
set1 = {10, 20, 30, 40}

# Create the second set
set2 = {30, 40, 50, 60}

# Display both sets
print("First Set:", set1)
print("Second Set:", set2)

# Find elements present in set1 but not in set2
difference_set1 = set1.difference(set2)

# Find elements present in set2 but not in set1
difference_set2 = set2.difference(set1)

# Display both differences
print("Set1 - Set2:", difference_set1)
print("Set2 - Set1:", difference_set2)

# Expected Output (element order may vary):
# First Set: {10, 20, 30, 40}
# Second Set: {30, 40, 50, 60}
# Set1 - Set2: {10, 20}
# Set2 - Set1: {50, 60}
