
# Program 119: Add a New Key-Value Pair to a Dictionary

# Create a dictionary containing student information
student = {
    "name": "Rohini",
    "age": 22,
    "course": "Python"
}

# Display the original dictionary
print("Original Dictionary:", student)

# Add a new key-value pair to the dictionary
# "city" is the new key and "Mumbai" is its value
student["city"] = "Mumbai"

# Add another key-value pair
student["college"] = "ABC College"

# Display the updated dictionary
print("Updated Dictionary:", student)

# Expected Output:
# Original Dictionary: {'name': 'Rohini', 'age': 22, 'course': 'Python'}
# Updated Dictionary: {'name': 'Rohini', 'age': 22, 'course': 'Python', 'city': 'Mumbai', 'college': 'ABC College'}
