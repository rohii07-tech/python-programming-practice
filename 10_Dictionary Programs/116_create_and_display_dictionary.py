# Program 116: Create and Display a Dictionary

# Create a dictionary containing student details
student = {
    "name": "Rohini",
    "age": 25,
    "course": "Python",
    "city": "Pune"
}

# Display the complete dictionary
print("Student Details:", student)

# Access and display individual values using keys
print("Student Name:", student["name"])
print("Student Age:", student["age"])
print("Student Course:", student["course"])
print("Student City:", student["city"])

# Display the data type
print("Data Type:", type(student))

# Expected Output:
# Student Details: {'name': 'Rohini', 'age': 25, 'course': 'Python', 'city': 'Pune'}
# Student Name: Rohini
# Student Age: 25
# Student Course: Python
# Student City: Pune
# Data Type: <class 'dict'>
