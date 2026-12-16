
# Program 141: Function with Keyword Arguments

# Define a function with three parameters
def display_student(name, age, city):

    # Display the student's name
    print("Student Name:", name)

    # Display the student's age
    print("Student Age:", age)

    # Display the student's city
    print("Student City:", city)

# Call the function using keyword arguments
# Arguments are passed using parameter names
display_student(city="Mumbai", name="Rohini", age=25)

# Expected Output:
# Student Name: Rohini
# Student Age: 25
# Student City: Mumbai
