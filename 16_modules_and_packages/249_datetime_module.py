
# Program 249: Use Built-in datetime Module

# Import the datetime module
import datetime

# Get the current date
current_date = datetime.date.today()

# Get the current date and time
current_datetime = datetime.datetime.now()

# Get the current time
current_time = datetime.datetime.now().time()

# Create a specific date
specific_date = datetime.date(2026, 12, 25)

# Format the current date
formatted_date = current_date.strftime("%d-%m-%Y")

# Display all results
print("Current Date:", current_date)
print("Current Date and Time:", current_datetime)
print("Current Time:", current_time)
print("Specific Date:", specific_date)
print("Formatted Date:", formatted_date)

# Expected Output (example only; current date and time will vary):
# Current Date: 2026-12-17
# Current Date and Time: 2026-12-17 15:30:00.123456
# Current Time: 15:30:00.123456
# Specific Date: 2026-12-25
# Formatted Date: 17-12-2026
