
# Program 127: Merge Two Dictionaries

# Create the first dictionary
student_details = {
    "name": "Rohini",
    "age": 22
}

# Create the second dictionary
student_course = {
    "course": "Python",
    "city": "Mumbai"
}

# Display both original dictionaries
print("First Dictionary:", student_details)
print("Second Dictionary:", student_course)

# Create a copy of the first dictionary
merged_dictionary = student_details.copy()

# Merge the second dictionary into the copied dictionary
# update() adds new key-value pairs to the dictionary
merged_dictionary.update(student_course)

# Display the merged dictionary
print("Merged Dictionary:", merged_dictionary)

# Expected Output:
# First Dictionary: {'name': 'Rohini', 'age': 22}
# Second Dictionary: {'course': 'Python', 'city': 'Mumbai'}
# Merged Dictionary: {'name': 'Rohini', 'age': 22, 'course': 'Python', 'city': 'Mumbai'}
