
# Program 140: Function with Default Arguments

# Define a function with a default argument
# "India" is the default value of the country parameter
def greet(name, country="India"):

    # Display the person's name
    print("Hello", name)

    # Display the person's country
    print("You are from", country)

# Call the function with only one argument
# Python uses the default country value "India"
greet("Rohini")

# Call the function with two arguments
# The passed value "USA" replaces the default value
greet("Amit", "USA")

# Expected Output:
# Hello Rohini
# You are from India
# Hello Amit
# You are from USA
