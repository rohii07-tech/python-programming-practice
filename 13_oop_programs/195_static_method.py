
# Program 195: Create a Static Method

# Define a class named Calculator
class Calculator:

    # Define a static method
    # Static methods do not require self or cls
    @staticmethod
    def add_numbers(num1, num2):

        # Calculate the sum of two numbers
        result = num1 + num2

        # Display the result
        print("Sum:", result)

    @staticmethod
    def multiply_numbers(num1, num2):

        # Multiply two numbers
        result = num1 * num2

        # Display the result
        print("Multiplication:", result)


# Call static methods using the class name
Calculator.add_numbers(10, 20)

Calculator.multiply_numbers(5, 4)


# Expected Output:
# Sum: 30
# Multiplication: 20
