
# Program 65: Find the Smallest Element in a List

# Create a list containing numbers.
numbers = [45, 20, 80, 10, 35]

# Check whether the list is empty.
if len(numbers) == 0:
    print("The list is empty.")

else:
    # Assume the first element is the smallest.
    smallest = numbers[0]

    # Loop through each element in the list.
    for number in numbers:

        # Compare the current number with the smallest.
        if number < smallest:

            # If the current number is smaller,
            # update the smallest variable.
            smallest = number

    # Display the smallest element.
    print("Smallest element:", smallest)

# Expected Output:
# Smallest element: 10

# Another way using the built-in min() function.
print("Smallest using min():", min(numbers))

# Expected Output:
# Smallest using min(): 10
