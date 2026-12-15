# Program 82: Move All Zeros to the End of a List

# Create a list containing zeros and non-zero numbers
numbers = [0, 10, 0, 20, 30, 0, 40]

# Create an empty list to store non-zero numbers
non_zero_numbers = []

# Create an empty list to store zeros
zeros = []

# Display the original list
print("Original List:", numbers)

# Check each number in the original list
for num in numbers:

    # Check whether the number is not equal to zero
    if num != 0:

        # Add non-zero numbers to the first list
        non_zero_numbers.append(num)

    else:

        # Add zeros to the second list
        zeros.append(num)

# Combine non-zero numbers followed by zeros
# The + operator joins both lists
result = non_zero_numbers + zeros

# Display the final list
print("List After Moving Zeros:", result)


# Expected Output:
# Original List: [0, 10, 0, 20, 30, 0, 40]
# List After Moving Zeros: [10, 20, 30, 40, 0, 0, 0]
