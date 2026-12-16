
# Program 125: Get All Key-Value Pairs from a Dictionary

# Create a dictionary containing student information
student = {
    "name": "Rohini",
    "age": 22,
    "course": "Python",
    "city": "Mumbai"
}

# Display the original dictionary
print("Student Dictionary:", student)

# Get all key-value pairs using items()
# items() returns each key and its corresponding value
all_items = student.items()

# Display all key-value pairs
print("All Key-Value Pairs:", all_items)

# Convert dictionary items into a list
# Each key-value pair becomes a tuple inside the list
items_list = list(student.items())

# Display items as a list
print("Items as a List:", items_list)

# Expected Output:
# Student Dictionary: {'name': 'Rohini', 'age': 22, 'course': 'Python', 'city': 'Mumbai'}
# All Key-Value Pairs: dict_items([('name', 'Rohini'), ('age', 22), ('course', 'Python'), ('city', 'Mumbai')])
# Items as a List: [('name', 'Rohini'), ('age', 22), ('course', 'Python'), ('city', 'Mumbai')]
