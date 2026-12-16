
# Program 143: Function with Arbitrary Keyword Arguments (**kwargs)

# Define a function using **kwargs
# **kwargs accepts multiple keyword arguments
def display_student(**details):

    # Display the complete dictionary
    print("Student Details:", details)

    # Loop through each key-value pair in the dictionary
    for key, value in details.items():

        # Display each key and its corresponding value
        print(key, ":", value)

# Call the function with multiple keyword arguments
display_student(name="Rohini", age=25, city="Mumbai", course="Python")

# Expected Output:
# Student Details: {'name': 'Rohini', 'age': 25, 'city': 'Mumbai', 'course': 'Python'}
# name : Rohini
# age : 25
# city : Mumbai
# course : Python
