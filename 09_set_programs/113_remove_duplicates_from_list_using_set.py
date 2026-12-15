# Program 113: Remove Duplicate Elements from a List Using a Set

# Create a list containing duplicate elements
numbers = [10, 20, 30, 20, 40, 10, 50, 30]

# Display the original list
print("Original List:", numbers)

# Convert the list into a set
# set() automatically removes duplicate elements
unique_set = set(numbers)

# Convert the set back into a list
# list() changes the set into a list
unique_list = list(unique_set)

# Display the list without duplicates
print("List Without Duplicates:", unique_list)

# Expected Output:
# Original List: [10, 20, 30, 20, 40, 10, 50, 30]
# List Without Duplicates: [10, 20, 30, 40, 50]
# Note: The order of elements in the final list may vary
# because sets are unordered.
