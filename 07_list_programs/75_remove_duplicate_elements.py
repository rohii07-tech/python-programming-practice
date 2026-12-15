# Program 75: Remove Duplicate Elements from a List

# Create a list containing duplicate elements
numbers = [10, 20, 10, 30, 20, 40, 50]

# Create an empty list to store unique elements
unique_numbers = []

# Display the original list
print("Original List:", numbers)

# Check each element in the original list
for num in numbers:

    # Check whether the element is already present
    if num not in unique_numbers:

        # If not present, add it to the new list
        unique_numbers.append(num)

# Display the list without duplicates
print("List Without Duplicates:", unique_numbers)


# Expected Output:
# Original List: [10, 20, 10, 30, 20, 40, 50]
# List Without Duplicates: [10, 20, 30, 40, 50]
