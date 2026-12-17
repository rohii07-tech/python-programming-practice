
# Program 254: Use Module Aliases in Python

# Import math module using alias m
import math as m

# Import statistics module using alias st
import statistics as st

# Create a list of numbers
numbers = [10, 20, 30, 40, 50]

# Calculate square root using math alias
square_root = m.sqrt(64)

# Calculate factorial using math alias
factorial_value = m.factorial(5)

# Calculate mean using statistics alias
mean_value = st.mean(numbers)

# Calculate median using statistics alias
median_value = st.median(numbers)

# Display the results
print("Square Root:", square_root)
print("Factorial:", factorial_value)
print("Mean:", mean_value)
print("Median:", median_value)

# Expected Output:
# Square Root: 8.0
# Factorial: 120
# Mean: 30
# Median: 30
