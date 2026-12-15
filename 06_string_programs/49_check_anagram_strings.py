
# Program 49: Check Anagram Strings

# Take two strings from the user.
text1 = input("Enter first string: ")
text2 = input("Enter second string: ")

# Convert both strings into lowercase.
# This makes the comparison case-insensitive.
text1 = text1.lower()
text2 = text2.lower()

# Remove spaces from both strings.
text1 = text1.replace(" ", "")
text2 = text2.replace(" ", "")

# Sort the characters of both strings.
# sorted() arranges characters in alphabetical order.
sorted_text1 = sorted(text1)
sorted_text2 = sorted(text2)

# Compare the sorted character lists.
if sorted_text1 == sorted_text2:
    print("The strings are anagrams.")
else:
    print("The strings are not anagrams.")

# Expected Output 1:
# Enter first string: listen
# Enter second string: silent
# The strings are anagrams.

# Expected Output 2:
# Enter first string: hello
# Enter second string: world
# The strings are not anagrams.

# Expected Output 3:
# Enter first string: Dormitory
# Enter second string: Dirty room
# The strings are anagrams.
