
# Program 252: Use Built-in statistics Module

# Import the statistics module
import statistics

# Create a list of numbers
numbers = [10, 20, 20, 30, 40, 50, 60]

# Calculate the mean (average)
mean_value = statistics.mean(numbers)

# Calculate the median (middle value)
median_value = statistics.median(numbers)

# Calculate the mode (most frequently occurring value)
mode_value = statistics.mode(numbers)

# Calculate the standard deviation
std_deviation = statistics.stdev(numbers)

# Calculate the variance
variance_value = statistics.variance(numbers)

# Display the results
print("Numbers:", numbers)
print("Mean:", mean_value)
print("Median:", median_value)
print("Mode:", mode_value)
print("Standard Deviation:", round(std_deviation, 2))
print("Variance:", variance_value)

# Expected Output:
# Numbers: [10, 20, 20, 30, 40, 50, 60]
# Mean: 32.857142857142854
# Median: 30
# Mode: 20
# Standard Deviation: 17.97
# Variance: 322.44897959183675
