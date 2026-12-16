
# Program 131: Find the Sum of Dictionary Values

# Create a dictionary containing subject names and marks
marks = {
    "Python": 85,
    "Java": 90,
    "SQL": 80,
    "HTML": 75
}

# Display the original dictionary
print("Dictionary:", marks)

# Get all values from the dictionary
# values() returns: 85, 90, 80, 75
values = marks.values()

# Calculate the sum of all dictionary values
total = sum(values)

# Display the total
print("Sum of dictionary values:", total)

# Expected Output:
# Dictionary: {'Python': 85, 'Java': 90, 'SQL': 80, 'HTML': 75}
# Sum of dictionary values: 330
