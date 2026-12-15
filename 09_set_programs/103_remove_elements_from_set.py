# Program 103: Remove Elements from a Set

# Create a set
numbers = {10, 20, 30, 40, 50}

# Display the original set
print("Original Set:", numbers)

# Remove element 30 using remove()
numbers.remove(30)

# Display the set after removal
print("After Removing 30:", numbers)

# Remove element 40 using discard()
numbers.discard(40)

# Display the final set
print("Final Set:", numbers)

# Expected Output (element order may vary):
# Original Set: {10, 20, 30, 40, 50}
# After Removing 30: {10, 20, 40, 50}
# Final Set: {10, 20, 50}
