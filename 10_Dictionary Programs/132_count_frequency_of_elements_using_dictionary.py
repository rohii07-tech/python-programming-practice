
# Program 132: Count Frequency of Elements Using a Dictionary

# Create a list containing repeated numbers
numbers = [10, 20, 10, 30, 20, 10]

# Create an empty dictionary to store frequencies
frequency = {}

# Display the original list
print("Original List:", numbers)

# Loop through each number in the list
for number in numbers:

    # Check whether the number already exists in the dictionary
    if number in frequency:

        # If it exists, increase its count by 1
        frequency[number] += 1

    else:

        # If it does not exist, add it with an initial count of 1
        frequency[number] = 1

# Display the frequency of each number
print("Frequency of elements:")

# Loop through dictionary key-value pairs
for number, count in frequency.items():

    # Display each number and its frequency
    print(number, "appears", count, "times")

# Expected Output:
# Original List: [10, 20, 10, 30, 20, 10]
# Frequency of elements:
# 10 appears 3 times
# 20 appears 2 times
# 30 appears 1 times
