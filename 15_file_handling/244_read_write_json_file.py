
# Program 244: Read and Write JSON Files

# Import the json module
import json

# Specify the JSON file name
file_name = "student.json"

# Create a dictionary containing student details
student = {
    "name": "Rohini",
    "age": 25,
    "city": "Pune",
    "course": "Python"
}

# Open the JSON file in write mode
with open(file_name, "w") as file:

    # Write dictionary data into the JSON file
    json.dump(student, file, indent=4)

# Display writing success message
print("JSON file created successfully!")

# Open the JSON file in read mode
with open(file_name, "r") as file:

    # Read JSON data and convert it into a Python dictionary
    data = json.load(file)

# Display the retrieved JSON data
print("\nStudent Details:")

# Display each dictionary item
for key, value in data.items():

    print(key, ":", value)

# Expected Output:
# JSON file created successfully!
#
# Student Details:
# name : Rohini
# age : 25
# city : Pune
# course : Python
