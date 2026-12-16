
# Program 179: Count Occurrences of an Element Using Recursion

# Define a recursive function
def count_occurrences(numbers, target, index):

    # Base condition:
    # If index reaches the list length,
    # there are no more elements to check
    if index == len(numbers):
        return 0

    # Check whether the current element matches the target
    if numbers[index] == target:

        # Count 1 for the matching element
        # Add the count from the remaining recursive calls
        return 1 + count_occurrences(numbers, target, index + 1)

    else:

        # If the current element does not match,
        # continue searching without adding to the count
        return count_occurrences(numbers, target, index + 1)


# Create a list
numbers = [10, 20, 10, 30, 10, 40]

# Display the original list
print("Original List:", numbers)

# Take the element from the user
target = int(input("Enter the element to count: "))

# Call the recursive function starting at index 0
result = count_occurrences(numbers, target, 0)

# Display the total occurrences
print("Total Occurrences:", result)


# Expected Output:
# Original List: [10, 20, 10, 30, 10, 40]
# Enter the element to count: 10
# Total Occurrences: 3
