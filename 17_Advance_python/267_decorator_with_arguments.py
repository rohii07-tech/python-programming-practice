
# Program 267: Decorator with Arguments in Python

# Create a decorator function.
def my_decorator(original_function):

    # Wrapper accepts arguments for the original function.
    def wrapper(name):

        # Display a message before function execution.
        print("Function execution started")

        # Pass the argument to the original function.
        original_function(name)

        # Display a message after function execution.
        print("Function execution completed")

    # Return the wrapper function.
    return wrapper


# Apply the decorator.
@my_decorator
def greet(name):

    # Display a personalized greeting.
    print("Hello,", name)


# Call the decorated function with an argument.
greet("Rohini")


# Example 2: Decorator with multiple arguments.

def my_decorator_multiple(original_function):

    # *args accepts any number of positional arguments.
    # **kwargs accepts any number of keyword arguments.
    def wrapper(*args, **kwargs):

        print("Calculating result...")

        # Pass all arguments to the original function.
        result = original_function(*args, **kwargs)

        print("Calculation completed")

        # Return the original function's result.
        return result

    return wrapper


@my_decorator_multiple
def add(a, b):

    # Return the sum of two numbers.
    return a + b


# Call the decorated function.
result = add(10, 20)

print("Addition:", result)


# Expected Output:
# Function execution started
# Hello, Rohini
# Function execution completed
# Calculating result...
# Calculation completed
# Addition: 30
