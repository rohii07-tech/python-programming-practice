
# Program 139: Function with Multiple Parameters

# Define a function with three parameters
def calculate_marks(subject1, subject2, subject3):

    # Calculate the total marks of three subjects
    total = subject1 + subject2 + subject3

    # Calculate the percentage (assuming each subject is out of 100)
    percentage = (total / 300) * 100

    # Display the total marks
    print("Total Marks:", total)

    # Display the percentage
    print("Percentage:", percentage, "%")

# Call the function by passing three arguments
calculate_marks(85, 90, 95)

# Expected Output:
# Total Marks: 270
# Percentage: 90.0 %
