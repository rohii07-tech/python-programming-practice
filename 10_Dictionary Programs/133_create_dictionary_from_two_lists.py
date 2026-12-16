
# Program 133: Create a Dictionary from Two Lists

# Create the first list containing student names (keys)
names = ["Amit", "Rohini", "Priya"]

# Create the second list containing student marks (values)
marks = [85, 90, 95]

# Display both original lists
print("Names:", names)
print("Marks:", marks)

# Create an empty dictionary
student = {}

# Use zip() to combine corresponding elements from both lists
# Loop through each name and its corresponding mark
for name, mark in zip(names, marks):

    # Add the name as a key and mark as its value
    student[name] = mark

# Display the created dictionary
print("Student Dictionary:", student)

# Expected Output:
# Names: ['Amit', 'Rohini', 'Priya']
# Marks: [85, 90, 95]
# Student Dictionary: {'Amit': 85, 'Rohini': 90, 'Priya': 95}
