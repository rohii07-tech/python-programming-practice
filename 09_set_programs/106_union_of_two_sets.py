# Program 106: Find the Union of Two Sets

# Create the first set
set1 = {10, 20, 30, 40}

# Create the second set
set2 = {30, 40, 50, 60}

# Display both sets
print("First Set:", set1)
print("Second Set:", set2)

# Find the union using union()
# Union combines all elements from both sets
# Duplicate elements are included only once
union_set = set1.union(set2)

# Display the union
print("Union of Sets:", union_set)

# Expected Output (element order may vary):
# First Set: {10, 20, 30, 40}
# Second Set: {30, 40, 50, 60}
# Union of Sets: {10, 20, 30, 40, 50, 60}
