
# Program 220: Handle KeyError in Python

# Create a dictionary containing student details
student = {
    "name": "Rohini",
    "age": 22,
    "course": "Python",
    "city": "Pune"
}

try:

    # Display dictionary details
    print("Student Details:", student)

    # Ask the user to enter a dictionary key
    key = input("Enter the key you want to access: ")

    # Access the dictionary value using the key
    value = student[key]

    # Display the key and its value
    print("Value:", value)

# Handle KeyError
except KeyError:

    # Display an error message
    print("Error: The entered key does not exist.")

# Expected Output 1:
# Student Details: {'name': 'Rohini', 'age': 22, 'course': 'Python', 'city': 'Pune'}
# Enter the key you want to access: name
# Value: Rohini

# Expected Output 2:
# Student Details: {'name': 'Rohini', 'age': 22, 'course': 'Python', 'city': 'Pune'}
# Enter the key you want to access: salary
# Error: The entered key does not exist.
