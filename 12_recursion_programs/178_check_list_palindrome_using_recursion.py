
# Program 178: Check Whether a List Is a Palindrome Using Recursion

# Define a recursive function
def is_palindrome(numbers, start, end):

    # Base condition:
    # If start becomes equal to or greater than end,
    # all elements have been checked successfully
    if start >= end:
        return True

    # Compare the first and last elements
    if numbers[start] != numbers[end]:

        # If they are different, the list is not a palindrome
        return False

    # Recursive call:
    # Move start one position forward
    # Move end one position backward
    return is_palindrome(numbers, start + 1, end - 1)


# Create a list
numbers = [10, 20, 30, 20, 10]

# Display the original list
print("Original List:", numbers)

# Call the recursive function
# start = 0 means the first index
# end = len(numbers) - 1 means the last index
result = is_palindrome(numbers, 0, len(numbers) - 1)

# Display the result
if result:
    print("The list is a Palindrome.")
else:
    print("The list is not a Palindrome.")


# Expected Output:
# Original List: [10, 20, 30, 20, 10]
# The list is a Palindrome.
