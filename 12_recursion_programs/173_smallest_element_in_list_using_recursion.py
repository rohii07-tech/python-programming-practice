
# Program 173: Find Smallest Element in a List Using Recursion

# Define a recursive function
def find_smallest(numbers, index, smallest):

    # Base condition:
    # Stop when all list elements have been checked
    if index == len(numbers):
        return smallest

    # Compare the current element with smallest
    if numbers[index] < smallest:

        # Update smallest if current element is smaller
        smallest = numbers[index]

    # Recursive call:
    # Move to the next index
    return find_smallest(numbers, index + 1, smallest)


# Create a list of numbers
numbers = [45, 20, 10, 80, 35]

# Display the original list
print("Original List:", numbers)

# Check whether the list is empty
if len(numbers) == 0:
    print("The list is empty.")

else:
    # Start recursion from index 1
    # First element is initially considered smallest
    result = find_smallest(numbers, 1, numbers[0])

    # Display the smallest element
    print("Smallest Element:", result)


# Expected Output:
# Original List: [45, 20, 10, 80, 35]
# Smallest Element: 10
