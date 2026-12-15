# Program 77: Count the Occurrences of Each Element in a List

# Create a list containing repeated elements
numbers = [10, 20, 10, 30, 20, 10, 40]

# Create an empty dictionary to store element frequencies
frequency = {}

# Display the original list
print("Original List:", numbers)

# Check each element in the list
for num in numbers:

    # Check whether the element already exists in the dictionary
    if num in frequency:

        # If it exists, increase its count by 1
        frequency[num] = frequency[num] + 1

    else:

        # If it does not exist, add it with count 1
        frequency[num] = 1

# Display the frequency of each element
print("Element Frequency:")

for key, value in frequency.items():

    # key represents the element
    # value represents how many times it appears
    print(key, "appears", value, "times")


# Expected Output:
# Original List: [10, 20, 10, 30, 20, 10, 40]
# Element Frequency:
# 10 appears 3 times
# 20 appears 2 times
# 30 appears 1 times
# 40 appears 1 times
