
# Program 123: Get All Dictionary Keys

# Create a dictionary containing student information
student = {
    "name": "Rohini",
    "age": 22,
    "course": "Python",
    "city": "Mumbai"
}

# Display the complete dictionary
print("Student Dictionary:", student)

# Get all keys using the keys() method
all_keys = student.keys()

# Display all dictionary keys
print("All Dictionary Keys:", all_keys)

# Convert dictionary keys into a list
keys_list = list(student.keys())

# Display keys as a list
print("Keys as a List:", keys_list)

# Expected Output:
# Student Dictionary: {'name': 'Rohini', 'age': 22, 'course': 'Python', 'city': 'Mumbai'}
# All Dictionary Keys: dict_keys(['name', 'age', 'course', 'city'])
# Keys as a List: ['name', 'age', 'course', 'city']
