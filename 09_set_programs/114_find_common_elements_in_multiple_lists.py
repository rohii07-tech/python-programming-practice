# Program 114: Find Common Elements in Multiple Lists Using Sets

# Create the first list
list1 = [10, 20, 30, 40, 50]

# Create the second list
list2 = [20, 30, 40, 60, 70]

# Create the third list
list3 = [30, 40, 50, 80, 90]

# Display all three lists
print("First List:", list1)
print("Second List:", list2)
print("Third List:", list3)

# Convert all lists into sets
# set() removes duplicate elements if any
set1 = set(list1)
set2 = set(list2)
set3 = set(list3)

# Find common elements in all three sets
# intersection() keeps only elements present in every set
common_elements = set1.intersection(set2, set3)

# Display the common elements
print("Common Elements:", common_elements)

# Expected Output:
# First List: [10, 20, 30, 40, 50]
# Second List: [20, 30, 40, 60, 70]
# Third List: [30, 40, 50, 80, 90]
# Common Elements: {30, 40}
