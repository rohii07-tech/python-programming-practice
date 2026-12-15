# Program 110: Check Whether Two Sets Are Equal

# Create the first set
set1 = {10, 20, 30, 40}

# Create the second set
# Elements are written in a different order
set2 = {40, 30, 20, 10}

# Display both sets
print("First Set:", set1)
print("Second Set:", set2)

# Compare both sets using ==
# Set order does not matter when comparing sets
if set1 == set2:

    # This block executes if both sets contain the same elements
    print("Both sets are equal")

else:

    # This block executes if their elements are different
    print("Both sets are not equal")

# Expected Output (element order may vary):
# First Set: {10, 20, 30, 40}
# Second Set: {10, 20, 30, 40}
# Both sets are equal
