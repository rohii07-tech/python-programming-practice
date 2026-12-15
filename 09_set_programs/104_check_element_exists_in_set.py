# Program 104: Check Whether an Element Exists in a Set

# Create a set
numbers = {10, 20, 30, 40, 50}

# Element we want to search for
search_element = 30

# Check whether the element exists in the set
if search_element in numbers:

    # This block executes if the element is present
    print(search_element, "exists in the set")

else:

    # This block executes if the element is not present
    print(search_element, "does not exist in the set")

# Expected Output:
# 30 exists in the set
