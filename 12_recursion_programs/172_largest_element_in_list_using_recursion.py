
# Program 172: Find Largest Element in a List Using Recursion

# Define a recursive function
def find_largest(numbers, index, largest):

    # Base condition:
    # If index reaches the list length,
    # all elements have been checked
    if index == len(numbers):
        return largest

    # Compare the current element with largest
    if numbers[index] > largest:

        # Update largest if current element is greater
        largest = numbers[index]

    # Recursive call:
    # Move to the next index
    return find_largest(numbers, index + 1, largest)


# Create a list of numbers
numbers = [10, 45, 20, 80, 35]

# Display the original list
print("Original List:", numbers)

# Check whether the list is empty
if len(numbers) == 0:
    print("The list is empty.")

else:
    # Start recursion from index 1
    # First element is initially considered largest
    result = find_largest(numbers, 1, numbers[0])

    # Display the largest element
    print("Largest Element:", result)


# Expected Output:
# Original List: [10, 45, 20, 80, 35]
# Largest Element: 80
