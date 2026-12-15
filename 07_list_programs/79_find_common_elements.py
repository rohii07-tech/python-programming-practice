# Program 79: Find Common Elements Between Two Lists

# Create the first list
list1 = [10, 20, 30, 40, 50]

# Create the second list
list2 = [30, 40, 50, 60, 70]

# Create an empty list to store common elements
common_elements = []

# Display both lists
print("First List:", list1)
print("Second List:", list2)

# Check each element in the first list
for num in list1:

    # Check whether the element is also present in the second list
    if num in list2:

        # Avoid adding the same common element more than once
        if num not in common_elements:

            # Add the common element to the result list
            common_elements.append(num)

# Display the common elements
print("Common Elements:", common_elements)


# Expected Output:
# First List: [10, 20, 30, 40, 50]
# Second List: [30, 40, 50, 60, 70]
# Common Elements: [30, 40, 50]
