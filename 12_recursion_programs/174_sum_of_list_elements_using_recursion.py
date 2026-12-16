
# Program 174: Calculate Sum of List Elements Using Recursion

# Define a recursive function
def calculate_sum(numbers, index):

    # Base condition:
    # If index reaches the list length,
    # no more elements are available
    if index == len(numbers):
        return 0

    # Add the current element to the sum
    # of the remaining list elements
    return numbers[index] + calculate_sum(numbers, index + 1)


# Create a list of numbers
numbers = [10, 20, 30, 40, 50]

# Display the original list
print("Original List:", numbers)

# Call the recursive function starting from index 0
result = calculate_sum(numbers, 0)

# Display the sum
print("Sum of List Elements:", result)


# Expected Output:
# Original List: [10, 20, 30, 40, 50]
# Sum of List Elements: 150
