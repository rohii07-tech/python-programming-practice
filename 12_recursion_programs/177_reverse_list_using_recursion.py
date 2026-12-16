
# Program 177: Reverse a List Using Recursion

# Define a recursive function
def reverse_list(numbers):

    # Base condition:
    # If the list is empty, return an empty list
    if len(numbers) == 0:
        return []

    # Take the last element of the list
    # numbers[-1] accesses the last element

    # Recursive call:
    # Reverse the remaining elements except the last one
    # numbers[:-1] selects all elements except the last one
    return [numbers[-1]] + reverse_list(numbers[:-1])


# Create a list
numbers = [10, 20, 30, 40, 50]

# Display the original list
print("Original List:", numbers)

# Call the recursive function
result = reverse_list(numbers)

# Display the reversed list
print("Reversed List:", result)


# Expected Output:
# Original List: [10, 20, 30, 40, 50]
# Reversed List: [50, 40, 30, 20, 10]
