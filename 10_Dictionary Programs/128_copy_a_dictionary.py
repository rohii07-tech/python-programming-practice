
# Program 128: Copy a Dictionary

# Create an original dictionary
student = {
    "name": "Rohini",
    "age": 22,
    "course": "Python",
    "city": "Mumbai"
}

# Display the original dictionary
print("Original Dictionary:", student)

# Create a copy using copy()
student_copy = student.copy()

# Display the copied dictionary
print("Copied Dictionary:", student_copy)

# Update the age in the copied dictionary
student_copy["age"] = 23

# Add a new key-value pair to the copied dictionary
student_copy["college"] = "ABC College"

# Display both dictionaries after modification
print("Original Dictionary After Changes:", student)
print("Copied Dictionary After Changes:", student_copy)

# Expected Output:
# Original Dictionary: {'name': 'Rohini', 'age': 22, 'course': 'Python', 'city': 'Mumbai'}
# Copied Dictionary: {'name': 'Rohini', 'age': 22, 'course': 'Python', 'city': 'Mumbai'}
# Original Dictionary After Changes: {'name': 'Rohini', 'age': 22, 'course': 'Python', 'city': 'Mumbai'}
# Copied Dictionary After Changes: {'name': 'Rohini', 'age': 23, 'course': 'Python', 'city': 'Mumbai', 'college': 'ABC College'}
