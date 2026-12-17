
# Program 255: Explore __name__ Attribute

# Create a function
def greet():
    print("Hello! Welcome to Python Modules.")


# Check whether this file is running directly
if __name__ == "__main__":

    # This block executes only when this file
    # is run directly, not when imported
    print("This file is running directly.")

    greet()


# Expected Output when running this file:
# This file is running directly.
# Hello! Welcome to Python Modules.
