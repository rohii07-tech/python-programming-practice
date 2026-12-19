
# Program 284: Type Hints in Python

# Example 1: Type hints for variables.

name: str = "Rohini"
age: int = 25
salary: float = 35000.50
is_employee: bool = True

print("Name:", name)
print("Age:", age)
print("Salary:", salary)
print("Employee:", is_employee)


# Example 2: Type hints in function parameters.

def greet(name: str) -> str:

    # name is expected to be a string.
    # -> str indicates that the function returns a string.
    return "Hello " + name


message = greet("Rohini")
print("Greeting:", message)


# Example 3: Function with integer parameters.

def add(a: int, b: int) -> int:

    # Both parameters are expected to be integers.
    # The return value is also expected to be an integer.
    return a + b


result = add(10, 20)
print("Addition:", result)


# Example 4: Type hints with a list.

def display_numbers(numbers: list[int]) -> None:

    # list[int] means a list containing integers.
    # None means the function does not return a value.
    for number in numbers:
        print(number)


display_numbers([10, 20, 30, 40])


# Example 5: Type hints with a dictionary.

def display_employee(employee: dict[str, str]) -> None:

    # Dictionary keys and values are expected to be strings.
    print("Employee Name:", employee["name"])
    print("Department:", employee["department"])


employee = {
    "name": "Rohini",
    "department": "IT"
}

display_employee(employee)


# Example 6: Function accepting multiple possible types.

def display_id(employee_id: int | str) -> None:

    # The employee ID can be either an integer or a string.
    print("Employee ID:", employee_id)


display_id(101)
display_id("EMP101")


# Expected Output:

# Name: Rohini
# Age: 25
# Salary: 35000.5
# Employee: True
# Greeting: Hello Rohini
# Addition: 30
# 10
# 20
# 30
# 40
# Employee Name: Rohini
# Department: IT
# Employee ID: 101
# Employee ID: EMP101
