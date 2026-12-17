
# Program 266: Decorator Basics in Python

# Example 1: Create a decorator function.

def my_decorator(original_function):

    # This inner function adds extra functionality.
    def wrapper():

        # Code executed before the original function.
        print("Before calling the function")

        # Call the original function.
        original_function()

        # Code executed after the original function.
        print("After calling the function")

    # Return the wrapper function.
    return wrapper


# Apply the decorator using @ syntax.
@my_decorator
def greet():

    # Original function logic.
    print("Hello! Welcome to Python.")


# Call the decorated function.
greet()


# Example 2: Create another decorated function.

@my_decorator
def display_message():

    # Original function logic.
    print("Learning Python Decorators")


# Call the decorated function.
display_message()


# Expected Output:
# Before calling the function
# Hello! Welcome to Python.
# After calling the function
# Before calling the function
# Learning Python Decorators
# After calling the function
