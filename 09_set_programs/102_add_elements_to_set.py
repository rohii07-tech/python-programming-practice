# Program 102: Add Elements to a Set

# Create a set
numbers = {10, 20, 30}

# Display the original set
print("Original Set:", numbers)

# Add a single element using add()
numbers.add(40)

# Display the set after adding an element
print("After Adding 40:", numbers)

# Try adding an existing element
# Sets do not store duplicate values
numbers.add(20)

# Display the final set
print("Final Set:", numbers)

# Expected Output (element order may vary):
# Original Set: {10, 20, 30}
# After Adding 40: {10, 20, 30, 40}
# Final Set: {10, 20, 30, 40}
