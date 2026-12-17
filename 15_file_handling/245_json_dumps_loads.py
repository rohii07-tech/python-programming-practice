
# Program 245: Handle JSON Data Using dumps() and loads()

# Import the json module
import json

# Create a Python dictionary
student = {
    "name": "Rohini",
    "age": 25,
    "city": "Pune",
    "course": "Python"
}

# Convert Python dictionary into JSON string
json_string = json.dumps(student, indent=4)

# Display JSON string
print("JSON String:")
print(json_string)

# Convert JSON string back into Python dictionary
python_data = json.loads(json_string)

# Display converted Python dictionary
print("\nPython Dictionary:")
print(python_data)

# Display individual dictionary values
print("\nStudent Name:", python_data["name"])
print("Student Age:", python_data["age"])
print("Student City:", python_data["city"])

# Expected Output:
# JSON String:
# {
#     "name": "Rohini",
#     "age": 25,
#     "city": "Pune",
#     "course": "Python"
# }
#
# Python Dictionary:
# {'name': 'Rohini', 'age': 25, 'city': 'Pune', 'course': 'Python'}
#
# Student Name: Rohini
# Student Age: 25
# Student City: Pune
