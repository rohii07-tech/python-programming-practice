
# Program 124: Get All Dictionary Values

# Create a dictionary containing student information
student = {
    "name": "Rohini",
    "age": 22,
    "course": "Python",
    "city": "Mumbai"
}

# Display the complete dictionary
print("Student Dictionary:", student)

# Get all values using the values() method
all_values = student.values()

# Display all dictionary values
print("All Dictionary Values:", all_values)

# Convert dictionary values into a list
values_list = list(student.values())

# Display values as a list
print("Values as a List:", values_list)

# Expected Output:
# Student Dictionary: {'name': 'Rohini', 'age': 22, 'course': 'Python', 'city': 'Mumbai'}
# All Dictionary Values: dict_values(['Rohini', 22, 'Python', 'Mumbai'])
# Values as a List: ['Rohini', 22, 'Python', 'Mumbai']
