# Program 115: Find Unique Elements in Two Lists

# Create the first list
list1 = [10, 20, 30, 40, 50]

# Create the second list
list2 = [30, 40, 50, 60, 70]

# Display both lists
print("First List:", list1)
print("Second List:", list2)

# Convert both lists into sets
# set() removes duplicate elements
set1 = set(list1)
set2 = set(list2)

# Find elements that are present in only one set
# Common elements are excluded
unique_elements = set1.symmetric_difference(set2)

# Display the unique elements
print("Unique Elements:", unique_elements)

# Expected Output (element order may vary):
# First List: [10, 20, 30, 40, 50]
# Second List: [30, 40, 50, 60, 70]
# Unique Elements: {10, 20, 60, 70}
