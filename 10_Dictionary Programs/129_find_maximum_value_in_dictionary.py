
# Program 129: Find the Maximum Value in a Dictionary

# Create a dictionary containing employee salaries
salaries = {
    "Rohini": 35000,
    "Priya": 42000,
    "Amit": 30000,
    "Sneha": 50000,
    "Rahul": 45000
}

# Display the salary dictionary
print("Employee Salaries:", salaries)

# Get all salary values from the dictionary
salary_values = salaries.values()

# Find the maximum salary using max()
maximum_salary = max(salary_values)

# Display the maximum salary
print("Maximum Salary:", maximum_salary)

# Expected Output:
# Employee Salaries: {'Rohini': 35000, 'Priya': 42000, 'Amit': 30000, 'Sneha': 50000, 'Rahul': 45000}
# Maximum Salary: 50000
