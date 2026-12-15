  
# Program 67: Find the Second Smallest Element in a List

# Create a list containing numbers.
numbers = [45, 20, 80, 10, 35]

# Create two variables to store the smallest values.
smallest = None
second_smallest = None

# Loop through each number in the list.
for number in numbers:

    # Check whether the current number is smaller
    # than the smallest number.
    if smallest is None or number < smallest:

        # The previous smallest becomes second smallest.
        second_smallest = smallest

        # Update the smallest number.
        smallest = number

    # Check whether the current number is greater than
    # smallest but smaller than second_smallest.
    elif number != smallest and (
        second_smallest is None or number < second_smallest
    ):

        # Update the second smallest number.
        second_smallest = number

# Check whether a second smallest number exists.
if second_smallest is None:
    print("Second smallest element does not exist.")

else:
    print("Smallest element:", smallest)
    print("Second smallest element:", second_smallest)

# Expected Output:
# Smallest element: 10
# Second smallest element: 20
