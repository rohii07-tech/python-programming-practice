
# Program 280: Regular Expressions Basics in Python

# Import the regular expression module.
import re


# Example 1: Check whether text contains digits.

text = "My employee ID is 12345"

# Search for one or more digits.
pattern = r"\d+"

result = re.search(pattern, text)

if result:
    print("Digits Found:", result.group())
else:
    print("No Digits Found")


# Example 2: Find all numbers in a sentence.

text = "I have 2 laptops and 3 mobile phones."

# Find every group of digits.
numbers = re.findall(r"\d+", text)

print("Numbers Found:", numbers)


# Example 3: Check whether a string starts with Hello.

text = "Hello Rohini"

# ^ checks the beginning of the string.
result = re.search(r"^Hello", text)

if result:
    print("String Starts with Hello")
else:
    print("String Does Not Start with Hello")


# Example 4: Check whether a string ends with Python.

text = "I am learning Python"

# $ checks the end of the string.
result = re.search(r"Python$", text)

if result:
    print("String Ends with Python")
else:
    print("String Does Not End with Python")


# Example 5: Check for a four-digit PIN.

pin = "4567"

# \d{4} matches exactly four digits.
result = re.fullmatch(r"\d{4}", pin)

if result:
    print("Valid Four-Digit PIN")
else:
    print("Invalid PIN")


# Expected Output:
# Digits Found: 12345
# Numbers Found: ['2', '3']
# String Starts with Hello
# String Ends with Python
# Valid Four-Digit PIN
