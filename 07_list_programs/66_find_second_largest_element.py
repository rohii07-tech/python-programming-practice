
# Program 66: Find the Second Largest Element in a List

# Create a list containing numbers.
numbers = [10, 45, 20, 80, 35]

# Create two variables to store the largest values.
largest = None
second_largest = None

# Loop through each number in the list.
for number in numbers:

    # Check whether the current number is greater
    # than the largest number.
    if largest is None or number > largest:

        # The previous largest becomes second largest.
        second_largest = largest

        # Update the largest number.
        largest = number

    # Check whether the number is smaller than largest
    # but greater than second_largest.
    elif number != largest and (
        second_largest is None or number > second_largest
    ):

        # Update the second largest number.
        second_largest = number

# Check whether a second largest number exists.
if second_largest is None:
    print("Second largest element does not exist.")

else:
    print("Largest element:", largest)
    print("Second largest element:", second_largest)

# Expected Output:
# Largest element: 80
# Second largest element: 45
