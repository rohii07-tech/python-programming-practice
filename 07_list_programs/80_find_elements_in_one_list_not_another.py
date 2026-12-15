# Program 80: Find Elements Present in One List but Not Another

# Create the first list
list1 = [10, 20, 30, 40, 50]

# Create the second list
list2 = [30, 40, 60, 70]

# Create an empty list to store the result
difference = []

# Display both lists
print("First List:", list1)
print("Second List:", list2)

# Check each element in the first list
for num in list1:

    # Check whether the element is NOT present in the second list
    if num not in list2:

        # Add the element to the result list
        difference.append(num)

# Display elements present only in the first list
print("Elements in First List but Not in Second List:", difference)


# Expected Output:
# First List: [10, 20, 30, 40, 50]
# Second List: [30, 40, 60, 70]
# Elements in First List but Not in Second List: [10, 20, 50]
