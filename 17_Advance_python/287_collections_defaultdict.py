
# Program 287: collections.defaultdict in Python

from collections import defaultdict

# Example 1: defaultdict with int
# int provides a default value of 0.

student_marks = defaultdict(int)

student_marks["Rohini"] = 85
student_marks["Amit"] = 90

print("Student Marks:", dict(student_marks))

# Priya does not exist.
# defaultdict automatically creates Priya with value 0.
print("Missing Student Marks:", student_marks["Priya"])

print("Updated Student Marks:", dict(student_marks))


# Example 2: Count words using defaultdict(int)

words = ["apple", "banana", "apple", "orange", "banana", "apple"]

word_count = defaultdict(int)

for word in words:
    # First occurrence starts with 0, then increases by 1.
    word_count[word] += 1

print("Word Count:", dict(word_count))


# Example 3: Group students using defaultdict(list)
# list provides an empty list as the default value.

students = [
    ("IT", "Rohini"),
    ("HR", "Amit"),
    ("IT", "Priya"),
    ("HR", "Rahul")
]

department_students = defaultdict(list)

for department, name in students:
    department_students[department].append(name)

print("Department Groups:", dict(department_students))


# Example 4: Store unique skills using defaultdict(set)
# set stores only unique values.

employee_skills = defaultdict(set)

employee_skills["Rohini"].add("Python")
employee_skills["Rohini"].add("SQL")
employee_skills["Rohini"].add("Python")  # Duplicate ignored

print("Employee Skills:", dict(employee_skills))


# Example 5: defaultdict with a custom default function

def default_message():
    return "Not Available"

employee_details = defaultdict(default_message)

employee_details["Rohini"] = "Software Developer"

print("Rohini Role:", employee_details["Rohini"])
print("Amit Role:", employee_details["Amit"])


# Expected Output:
#
# Student Marks: {'Rohini': 85, 'Amit': 90}
# Missing Student Marks: 0
# Updated Student Marks: {'Rohini': 85, 'Amit': 90, 'Priya': 0}
# Word Count: {'apple': 3, 'banana': 2, 'orange': 1}
# Department Groups: {'IT': ['Rohini', 'Priya'], 'HR': ['Amit', 'Rahul']}
# Employee Skills: {'Rohini': {'Python', 'SQL'}}
# Rohini Role: Software Developer
# Amit Role: Not Available
