
# Program 38: Reverse a String

# Take a string input from the user.
text = input("Enter a string: ")

# Reverse the string using slicing.
# [::-1] means read the string from end to beginning.
reversed_text = text[::-1]

# Display the reversed string.
print("Reversed string:", reversed_text)

# Expected Output 1:
# Enter a string: Python
# Reversed string: nohtyP

# Expected Output 2:
# Enter a string: Hello
# Reversed string: olleH
