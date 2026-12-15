# Program 99: Reverse a Tuple

# Create a tuple
numbers = (10, 20, 30, 40, 50)

# Display the original tuple
print("Original Tuple:", numbers)

# Reverse the tuple using slicing
# [::-1] means read all elements from right to left
reversed_tuple = numbers[::-1]

# Display the reversed tuple
print("Reversed Tuple:", reversed_tuple)

# Expected Output:
# Original Tuple: (10, 20, 30, 40, 50)
# Reversed Tuple: (50, 40, 30, 20, 10)
