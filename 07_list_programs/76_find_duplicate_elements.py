# Program 76: Find Duplicate Elements in a List

# Create a list containing duplicate elements
numbers = [10, 20, 10, 30, 20, 40, 50, 30]

# Create an empty list to store duplicate elements
duplicates = []

# Create an empty list to store elements already checked
checked = []

# Display the original list
print("Original List:", numbers)

# Check each element in the list
for num in numbers:

    # Check whether the element was already visited
    if num in checked:

        # Check whether it is already stored as a duplicate
        if num not in duplicates:

            # Add the duplicate element to the duplicates list
            duplicates.append(num)

    else:

        # Store the element as checked
        checked.append(num)

# Display duplicate elements
print("Duplicate Elements:", duplicates)


# Expected Output:
# Original List: [10, 20, 10, 30, 20, 40, 50, 30]
# Duplicate Elements: [10, 20, 30]
