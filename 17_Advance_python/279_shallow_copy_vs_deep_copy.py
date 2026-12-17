
# Program 279: Shallow Copy vs Deep Copy in Python

# Import the copy module.
import copy


# Example 1: Shallow Copy.

original_list = [[1, 2], [3, 4]]

# Create a shallow copy of the original list.
shallow_copy = copy.copy(original_list)

# Modify an element inside the nested list.
shallow_copy[0][0] = 100

print("Original List after Shallow Copy:", original_list)
print("Shallow Copy:", shallow_copy)


# Example 2: Deep Copy.

original_list = [[10, 20], [30, 40]]

# Create a deep copy of the original list.
deep_copy = copy.deepcopy(original_list)

# Modify an element inside the copied nested list.
deep_copy[0][0] = 500

print("Original List after Deep Copy:", original_list)
print("Deep Copy:", deep_copy)


# Example 3: Compare object identities.

numbers = [[1, 2], [3, 4]]

# Create shallow and deep copies.
shallow = copy.copy(numbers)
deep = copy.deepcopy(numbers)

# Check whether the outer objects are the same.
print("Original and Shallow Same Object:", numbers is shallow)
print("Original and Deep Same Object:", numbers is deep)

# Check whether the first nested objects are shared.
print("Nested Object Shared in Shallow:", numbers[0] is shallow[0])
print("Nested Object Shared in Deep:", numbers[0] is deep[0])


# Expected Output:
# Original List after Shallow Copy: [[100, 2], [3, 4]]
# Shallow Copy: [[100, 2], [3, 4]]
# Original List after Deep Copy: [[10, 20], [30, 40]]
# Deep Copy: [[500, 20], [30, 40]]
# Original and Shallow Same Object: False
# Original and Deep Same Object: False
# Nested Object Shared in Shallow: True
# Nested Object Shared in Deep: False
