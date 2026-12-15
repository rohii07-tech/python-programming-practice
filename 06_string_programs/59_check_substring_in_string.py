
# Program 59: Check Whether a Substring Exists in a String

# Take the main string from the user.
text = input("Enter the main string: ")

# Take the substring to search for.
substring = input("Enter the substring to search: ")

# Convert both strings to lowercase
# so that the search is case-insensitive.
text = text.lower()
substring = substring.lower()

# Check whether the substring exists in the main string.
if substring in text:

    # This block executes if the substring is found.
    print("Substring found!")

else:

    # This block executes if the substring is not found.
    print("Substring not found!")

# Expected Output 1:
# Enter the main string: I love Python programming
# Enter the substring to search: Python
# Substring found!

# Expected Output 2:
# Enter the main string: I love Python programming
# Enter the substring to search: Java
# Substring not found!
