# Program 112: Check Whether a Set Is a Superset

# Create the main set
set1 = {10, 20, 30, 40, 50}

# Create another set
set2 = {20, 30, 40}

# Display both sets
print("Main Set:", set1)
print("Second Set:", set2)

# Check whether set1 is a superset of set2
# Every element of set2 must exist in set1
if set1.issuperset(set2):

    # This block executes if set1 contains all elements of set2
    print("Main Set is a superset of Second Set")

else:

    # This block executes if set1 does not contain all elements
    print("Main Set is not a superset of Second Set")

# Expected Output:
# Main Set: {10, 20, 30, 40, 50}
# Second Set: {20, 30, 40}
# Main Set is a superset of Second Set
