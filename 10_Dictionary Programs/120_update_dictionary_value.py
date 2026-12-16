
# Program 120: Update a Dictionary Value

# Create a dictionary containing student information
student = {
    "name": "Rohini",
    "age": 22,
    "course": "Python",
    "city": "Pune"
}

# Display the original dictionary
print("Original Dictionary:", student)

# Update the age from 22 to 23
student["age"] = 23

# Update the city from Pune to Mumbai
student["city"] = "Mumbai"

# Update the course from Python to Java
student["course"] = "Java"

# Display the updated dictionary
print("Updated Dictionary:", student)

# Expected Output:
# Original Dictionary: {'name': 'Rohini', 'age': 22, 'course': 'Python', 'city': 'Pune'}
# Updated Dictionary: {'name': 'Rohini', 'age': 23, 'course': 'Java', 'city': 'Mumbai'}
