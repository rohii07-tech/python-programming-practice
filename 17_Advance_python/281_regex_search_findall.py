
# Program 281: Regex search() and findall() in Python

import re

# Example 1: Search for the first number in a sentence.

text = "Rohini has 25 books and 10 notebooks."

# \d+ means one or more digits.
# re.search() returns only the first matching number.
result = re.search(r"\d+", text)

if result:
    # group() returns the matched text.
    print("First Number Found:", result.group())
else:
    print("No Number Found")


# Example 2: Find all numbers in a sentence.

# findall() returns every matching number as a list.
numbers = re.findall(r"\d+", text)

print("All Numbers Found:", numbers)


# Example 3: Search for a specific word.

sentence = "Python is easy. I am learning Python."

# Search finds the first occurrence of Python.
result = re.search(r"Python", sentence)

if result:
    print("Word Found:", result.group())

    # start() returns the starting index of the match.
    print("Starting Position:", result.start())

    # end() returns the ending index (exclusive).
    print("Ending Position:", result.end())
else:
    print("Word Not Found")


# Example 4: Find all names beginning with A or a.

names = "Amit, Rohini, Anita, Akash, Priya"

# \b means word boundary.
# A means the name should start with A.
# \w* means zero or more word characters.
# IGNORECASE allows both uppercase A and lowercase a.
a_names = re.findall(r"\bA\w*", names, flags=re.IGNORECASE)

print("Names Starting with A:", a_names)


# Example 5: Find all 10-digit number sequences.

text = "Contacts: 9876543210, 9123456780"

# \d{10} means exactly 10 digits.
# \b ensures the number is a separate sequence.
mobile_numbers = re.findall(r"\b\d{10}\b", text)

print("10-Digit Numbers:", mobile_numbers)


# Expected Output:
# First Number Found: 25
# All Numbers Found: ['25', '10']
# Word Found: Python
# Starting Position: 0
# Ending Position: 6
# Names Starting with A: ['Amit', 'Anita', 'Akash']
# 10-Digit Numbers: ['9876543210', '9123456780']
