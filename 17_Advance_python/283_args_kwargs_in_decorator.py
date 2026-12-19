
# Program 283: Working with *args and **kwargs in a Decorator

# A decorator can add extra functionality to an existing function.

def my_decorator(func):

    # wrapper accepts any number of positional and keyword arguments.
    def wrapper(*args, **kwargs):

        print("Before Function Execution")

        # Pass all received arguments to the original function.
        result = func(*args, **kwargs)

        print("After Function Execution")

        # Return the original function's result.
        return result

    return wrapper


# Example 1: Function with two positional arguments.

@my_decorator
def add(a, b):
    print("Addition:", a + b)


add(10, 20)


# Example 2: Function with multiple positional arguments.

@my_decorator
def display_names(*names):
    print("Names:", names)


display_names("Rohini", "Amit", "Priya")


# Example 3: Function with keyword arguments.

@my_decorator
def employee_details(name, department):
    print("Employee Name:", name)
    print("Department:", department)


employee_details(name="Rohini", department="IT")


# Example 4: Function with both positional and keyword arguments.

@my_decorator
def student_details(name, *subjects, city="Unknown"):
    print("Student Name:", name)
    print("Subjects:", subjects)
    print("City:", city)


student_details(
    "Rohini",
    "Python",
    "Java",
    city="Mumbai"
)


# Expected Output:

# Before Function Execution
# Addition: 30
# After Function Execution

# Before Function Execution
# Names: ('Rohini', 'Amit', 'Priya')
# After Function Execution

# Before Function Execution
# Employee Name: Rohini
# Department: IT
# After Function Execution

# Before Function Execution
# Student Name: Rohini
# Subjects: ('Python', 'Java')
# City: Mumbai
# After Function Execution
