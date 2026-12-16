
# Program 176: Search an Element in a List Using Recursion

# Define a recursive function
def search_element(numbers, target, index):

    # Base condition 1:
    # If index reaches the list length,
    # the element was not found
    if index == len(numbers):
        return False

    # Check whether the current element matches the target
    if numbers[index] == target:
        return True

    # Recursive call:
    # Move to the next index and continue searching
    return search_element(numbers, target, index + 1)


# Create a list of numbers
numbers = [10, 20, 30, 40, 50]

# Display the original list
print("Original List:", numbers)

# Take the search element from the user
target = int(input("Enter the element to search: "))

# Call the recursive function starting from index 0
result = search_element(numbers, target, 0)

# Display the search result
if result:
    print("Element Found.")
else:
    print("Element Not Found.")


# Expected Output 1:
# Original List: [10, 20, 30, 40, 50]
# Enter the element to search: 30
# Element Found.

# Expected Output 2:
# Original List: [10, 20, 30, 40, 50]
# Enter the element to search: 60
# Element Not Found.
