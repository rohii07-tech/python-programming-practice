# Program 71: Find the Index of an Element in a List

# Create a list of numbers
numbers = [10, 20, 30, 40, 50]

# Element whose index we want to find
search_element = 30

# Check whether the element exists in the list
if search_element in numbers:

    # index() returns the position of the first matching element
    index = numbers.index(search_element)

    # Display the element and its index
    print("Element:", search_element)
    print("Index:", index)

else:
    # Display a message if the element is not found
    print("Element not found in the list")


# Expected Output:
# Element: 30
# Index: 2
