# Program 100: Sort a Tuple

# Create a tuple
numbers = (50, 20, 40, 10, 30)

# Display the original tuple
print("Original Tuple:", numbers)

# Sort the tuple in ascending order
# sorted() arranges elements from smallest to largest
# sorted() returns a list, so we convert it back into a tuple
ascending_tuple = tuple(sorted(numbers))

# Display the ascending order
print("Ascending Order:", ascending_tuple)

# Sort the tuple in descending order
# reverse=True arranges elements from largest to smallest
descending_tuple = tuple(sorted(numbers, reverse=True))

# Display the descending order
print("Descending Order:", descending_tuple)

# Expected Output:
# Original Tuple: (50, 20, 40, 10, 30)
# Ascending Order: (10, 20, 30, 40, 50)
# Descending Order: (50, 40, 30, 20, 10)
