
# Program 150: Calculate Simple Interest Using a Function

# Define a function with three parameters
def calculate_simple_interest(principal, rate, time):

    # Calculate simple interest using the formula
    # SI = (Principal * Rate * Time) / 100
    interest = (principal * rate * time) / 100

    # Return the calculated interest
    return interest


# Store the principal amount
principal = 10000

# Store the annual interest rate
rate = 5

# Store the time period in years
time = 2

# Call the function and store the returned result
simple_interest = calculate_simple_interest(principal, rate, time)

# Calculate the total amount including interest
total_amount = principal + simple_interest

# Display the simple interest
print("Principal Amount:", principal)
print("Rate of Interest:", rate, "%")
print("Time:", time, "years")
print("Simple Interest:", simple_interest)
print("Total Amount:", total_amount)

# Expected Output:
# Principal Amount: 10000
# Rate of Interest: 5 %
# Time: 2 years
# Simple Interest: 1000.0
# Total Amount: 11000.0
