# Program 84: Check Whether a List Is a Palindrome

# Create a list of numbers
numbers = [10, 20, 30, 20, 10]

# Display the original list
print("Original List:", numbers)

# Reverse the list using slicing
# [::-1] creates a new list in reverse order
reversed_list = numbers[::-1]

# Display the reversed list
print("Reversed List:", reversed_list)

# Compare the original list with the reversed list
# If both lists are equal, the list is a palindrome
if numbers == reversed_list:

    print("The list is a Palindrome")

else:

    print("The list is Not a Palindrome")


# Expected Output:
# Original List: [10, 20, 30, 20, 10]
# Reversed List: [10, 20, 30, 20, 10]
# The list is a Palindrome
