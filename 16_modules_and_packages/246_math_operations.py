  
# Program 246: Create a Custom Module

# Create a function to add two numbers
def add(a, b):
    return a + b


# Create a function to subtract two numbers
def subtract(a, b):
    return a - b


# Create a function to multiply two numbers
def multiply(a, b):
    return a * b


# Create a function to divide two numbers
def divide(a, b):

    # Check whether the second number is zero
    if b == 0:
        return "Cannot divide by zero"

    return a / b
