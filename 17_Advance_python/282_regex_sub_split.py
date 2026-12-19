
# Program 282: Regex sub() and split() in Python

import re

# Example 1: Replace spaces with hyphens.

text = "Python is easy to learn"

# re.sub() replaces all matching spaces with hyphens.
result = re.sub(r"\s", "-", text)

print("After Replacing Spaces:", result)


# Example 2: Replace all digits with *.

text = "My phone number is 9876543210"

# \d matches any digit.
# sub() replaces every digit with *.
result = re.sub(r"\d", "*", text)

print("Hidden Phone Number:", result)


# Example 3: Replace multiple spaces with a single space.

text = "Python    is     very     useful"

# \s+ matches one or more whitespace characters.
result = re.sub(r"\s+", " ", text)

print("Cleaned Text:", result)


# Example 4: Split a sentence using spaces.

sentence = "Python Java JavaScript PHP"

# re.split() splits the string wherever a space occurs.
languages = re.split(r"\s", sentence)

print("Languages:", languages)


# Example 5: Split text using comma or semicolon.

data = "Apple,Banana;Mango,Orange;Grapes"

# [,;] matches either a comma or semicolon.
fruits = re.split(r"[,;]", data)

print("Fruits:", fruits)


# Example 6: Limit the number of replacements.

text = "Python is easy and Python is powerful"

# count=1 means only the first matching occurrence is replaced.
result = re.sub(r"Python", "Java", text, count=1)

print("Limited Replacement:", result)


# Expected Output:
# After Replacing Spaces: Python-is-easy-to-learn
# Hidden Phone Number: My phone number is **********
# Cleaned Text: Python is very useful
# Languages: ['Python', 'Java', 'JavaScript', 'PHP']
# Fruits: ['Apple', 'Banana', 'Mango', 'Orange', 'Grapes']
# Limited Replacement: Java is easy and Python is powerful
