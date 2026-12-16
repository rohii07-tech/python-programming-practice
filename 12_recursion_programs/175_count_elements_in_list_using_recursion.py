
# Program 175: Count Elements in a List Using Recursion

# Define a recursive function
def count_elements(numbers, index):

    # Base condition:
    # If index reaches the list length,
    # no more elements are available
    if index == len(numbers):
        return 0

    # Count the current element as 1
    # Add it to the count of remaining elements
    return 1 + count_elements(numbers, index + 1)


# Create a list
numbers = [10, 20, 30, 40, 50]

# Display the original list
print("Original List:", numbers)

# Call the recursive function starting from index 0
result = count_elements(numbers, 0)

# Display the total number of elements
print("Total Elements:", result)


# Expected Output:
# Original List: [10, 20, 30, 40, 50]
# Total Elements: 5
