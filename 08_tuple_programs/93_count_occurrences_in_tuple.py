# Program 93: Count Occurrences of an Element in a Tuple

# Create a tuple containing repeated elements
numbers = (10, 20, 10, 30, 10, 40, 20)

# Element whose occurrence we want to count
search_element = 10

# Display the original tuple
print("Tuple:", numbers)

# Use count() to count how many times the element appears
occurrences = numbers.count(search_element)

# Display the result
print("Element:", search_element)
print("Occurrences:", occurrences)


# Expected Output:
# Tuple: (10, 20, 10, 30, 10, 40, 20)
# Element: 10
# Occurrences: 3
