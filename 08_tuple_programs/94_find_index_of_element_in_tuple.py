# Program 94: Find the Index of an Element in a Tuple

# Create a tuple
numbers = (10, 20, 30, 40, 50)

# Element whose index we want to find
search_element = 30

# Check whether the element exists in the tuple
if search_element in numbers:

    # index() returns the position of the element
    index_position = numbers.index(search_element)

    # Display the element and its index
    print("Element:", search_element)
    print("Index:", index_position)

else:
    # Display a message if the element is not found
    print("Element not found")

# Expected Output:
# Element: 30
# Index: 2
