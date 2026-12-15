
# Program 38: Reverse a String

# Logic:
# Step 1: Take a string as input from the user.
#
# Step 2: Use string slicing [::-1] to reverse the string.
#
# Step 3: [::-1] means:
#        Start = beginning of string (default)
#        Stop = end of string (default)
#        Step = -1 (move backwards)
#
# Step 4: Store the reversed string in reverse_string.
#
# Step 5: Print the reversed string.

# Formula:
# reversed_string = original_string[::-1]

# Expected Output:
# Enter a string: python
# Reversed string: nohtyp

original_string = input("Enter a string: ")

# Reverse the string using slicing
reverse_string = original_string[::-1]

print("Reversed string:", reverse_string)
