
# Program 130: Find the Minimum Value in a Dictionary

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

# Find the minimum salary using min()
minimum_salary = min(salary_values)

# Display the minimum salary
print("Minimum Salary:", minimum_salary)

# Expected Output:
# Employee Salaries: {'Rohini': 35000, 'Priya': 42000, 'Amit': 30000, 'Sneha': 50000, 'Rahul': 45000}
# Minimum Salary: 30000
