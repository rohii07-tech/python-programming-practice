
# Program 64: Find the Largest Element in a List

# Create a list containing numbers.
numbers = [10, 45, 20, 80, 35]

# Check whether the list is empty.
if len(numbers) == 0:
    print("The list is empty.")

else:
    # Assume the first element is the largest.
    largest = numbers[0]

    # Loop through each element in the list.
    for number in numbers:

        # Compare the current number with the largest.
        if number > largest:

            # If the current number is greater,
            # update the largest variable.
            largest = number

    # Display the largest element.
    print("Largest element:", largest)

# Expected Output:
# Largest element: 80

# Another way using the built-in max() function.
print("Largest using max():", max(numbers))

# Expected Output:
# Largest using max(): 80
