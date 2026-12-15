# Program 83: Rotate a List to the Right

# Create a list of numbers
numbers = [10, 20, 30, 40, 50]

# Number of positions to rotate
k = 2

# Display the original list
print("Original List:", numbers)

# Find the length of the list
n = len(numbers)

# Handle rotation when k is greater than the list length
# Modulus (%) gives the effective number of rotations
k = k % n

# Rotate the list to the right using slicing
# numbers[-k:] selects the last k elements
# numbers[:-k] selects all elements before the last k elements
rotated_list = numbers[-k:] + numbers[:-k]

# Display the rotated list
print("Rotated List:", rotated_list)


# Expected Output:
# Original List: [10, 20, 30, 40, 50]
# Rotated List: [40, 50, 10, 20, 30]
