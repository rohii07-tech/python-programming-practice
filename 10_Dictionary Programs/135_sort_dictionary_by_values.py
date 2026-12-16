
# Program 135: Sort a Dictionary by Values

# Create a dictionary containing student names and marks
students = {
    "Amit": 85,
    "Rohini": 95,
    "Priya": 75,
    "Rahul": 90
}

# Display the original dictionary
print("Original Dictionary:", students)

# Create an empty dictionary to store sorted items
sorted_students = {}

# sorted() arranges dictionary items based on their values
# item[1] represents the value (marks) in each key-value pair
for name, marks in sorted(students.items(), key=lambda item: item[1]):

    # Add the name and marks to the new dictionary in sorted order
    sorted_students[name] = marks

# Display the sorted dictionary
print("Dictionary Sorted by Values:", sorted_students)

# Expected Output:
# Original Dictionary: {'Amit': 85, 'Rohini': 95, 'Priya': 75, 'Rahul': 90}
# Dictionary Sorted by Values: {'Priya': 75, 'Amit': 85, 'Rahul': 90, 'Rohini': 95}
