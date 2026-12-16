
# Program 149: Calculate Area Using Functions

# Import math module to use the value of pi
import math

# Define a function to calculate rectangle area
def rectangle_area(length, width):

    # Calculate rectangle area
    area = length * width

    # Return the calculated area
    return area


# Define a function to calculate square area
def square_area(side):

    # Calculate square area
    area = side * side

    # Return the calculated area
    return area


# Define a function to calculate circle area
def circle_area(radius):

    # Calculate circle area using the formula pi * radius * radius
    area = math.pi * radius * radius

    # Return the calculated area
    return area


# Store rectangle dimensions
length = 10
width = 5

# Call rectangle function
rectangle = rectangle_area(length, width)

# Display rectangle area
print("Area of Rectangle:", rectangle)


# Store square side
side = 4

# Call square function
square = square_area(side)

# Display square area
print("Area of Square:", square)


# Store circle radius
radius = 3

# Call circle function
circle = circle_area(radius)

# Display circle area rounded to 2 decimal places
print("Area of Circle:", round(circle, 2))


# Expected Output:
# Area of Rectangle: 50
# Area of Square: 16
# Area of Circle: 28.27
