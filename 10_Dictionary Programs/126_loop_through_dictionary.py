
# Program 126: Loop Through a Dictionary

# Create a dictionary containing student information
student = {
    "name": "Rohini",
    "age": 22,
    "course": "Python",
    "city": "Mumbai"
}

# Display the complete dictionary
print("Student Dictionary:", student)

# Loop through dictionary keys
print("\nDictionary Keys:")

for key in student:
    # Each iteration gives one key from the dictionary
    print(key)

# Loop through dictionary values
print("\nDictionary Values:")

for value in student.values():
    # Each iteration gives one value from the dictionary
    print(value)

# Loop through both keys and values
print("\nDictionary Key-Value Pairs:")

for key, value in student.items():
    # Each iteration gives one key and its corresponding value
    print(key, ":", value)

# Expected Output:
# Student Dictionary: {'name': 'Rohini', 'age': 22, 'course': 'Python', 'city': 'Mumbai'}
#
# Dictionary Keys:
# name
# age
# course
# city
#
# Dictionary Values:
# Rohini
# 22
# Python
# Mumbai
#
# Dictionary Key-Value Pairs:
# name : Rohini
# age : 22
# course : Python
# city : Mumbai
