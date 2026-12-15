# Program 111: Check Whether a Set Is a Subset

# Create the main set
set1 = {10, 20, 30, 40, 50}

# Create another set
set2 = {20, 30, 40}

# Display both sets
print("Main Set:", set1)
print("Second Set:", set2)

# Check whether set2 is a subset of set1
# Every element of set2 must exist in set1
if set2.issubset(set1):

    # This block executes if set2 is a subset of set1
    print("Second Set is a subset of Main Set")

else:

    # This block executes if set2 contains an element
    # that is not present in set1
    print("Second Set is not a subset of Main Set")

# Expected Output:
# Main Set: {10, 20, 30, 40, 50}
# Second Set: {20, 30, 40}
# Second Set is a subset of Main Set
