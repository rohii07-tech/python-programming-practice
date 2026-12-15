# Program 109: Find the Symmetric Difference of Two Sets

# Create the first set
set1 = {10, 20, 30, 40}

# Create the second set
set2 = {30, 40, 50, 60}

# Display both sets
print("First Set:", set1)
print("Second Set:", set2)

# Find the symmetric difference
# This keeps elements that are present in either set,
# but removes elements that are common to both sets
result = set1.symmetric_difference(set2)

# Display the result
print("Symmetric Difference:", result)

# Expected Output (element order may vary):
# First Set: {10, 20, 30, 40}
# Second Set: {30, 40, 50, 60}
# Symmetric Difference: {10, 20, 50, 60}
