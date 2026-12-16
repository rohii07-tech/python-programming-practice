
# Program 121: Remove an Element from a Dictionary

# Create a dictionary containing student information
student = {
    "name": "Rohini",
    "age": 22,
    "course": "Python",
    "city": "Mumbai"
}

# Display the original dictionary
print("Original Dictionary:", student)

# Remove the element using pop()
# This removes the key "age" and returns its value
removed_value = student.pop("age")

print("Removed Value:", removed_value)

# Display dictionary after using pop()
print("After pop():", student)

# Remove the last inserted key-value pair using popitem()
removed_item = student.popitem()

print("Removed Item:", removed_item)

# Display dictionary after using popitem()
print("After popitem():", student)

# Expected Output:
# Original Dictionary: {'name': 'Rohini', 'age': 22, 'course': 'Python', 'city': 'Mumbai'}
# Removed Value: 22
# After pop(): {'name': 'Rohini', 'course': 'Python', 'city': 'Mumbai'}
# Removed Item: ('city', 'Mumbai')
# After popitem(): {'name': 'Rohini', 'course': 'Python'}
