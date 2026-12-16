
# Program 118: Access Dictionary Elements Using Keys

# Create a dictionary containing student information
student = {
    "name": "Rohini",
    "age": 22,
    "course": "Python",
    "city": "Mumbai"
}

# Access values using their keys
print("Student Name:", student["name"])
print("Student Age:", student["age"])
print("Student Course:", student["course"])
print("Student City:", student["city"])

# Access a value using the get() method
print("Student Name using get():", student.get("name"))

# Expected Output:
# Student Name: Rohini
# Student Age: 22
# Student Course: Python
# Student City: Mumbai
# Student Name using get(): Rohini
