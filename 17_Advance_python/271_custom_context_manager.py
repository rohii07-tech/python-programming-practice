
# Program 271: Create a Custom Context Manager in Python

# Create a custom context manager class.
class MyContextManager:

    # __enter__() executes when the with block starts.
    def __enter__(self):

        # Display a starting message.
        print("Entering the context manager")

        # Return a value that can be used inside the with block.
        return "Hello from Context Manager"

    # __exit__() executes when the with block finishes.
    def __exit__(self, exc_type, exc_value, traceback):

        # Display a closing message.
        print("Exiting the context manager")

        # False means exceptions are not suppressed.
        return False


# Create an object and use it with the with statement.
with MyContextManager() as message:

    # Display the value returned by __enter__().
    print(message)

    # Display a message inside the with block.
    print("Inside the with block")


# Example 2: Custom context manager for a file.

class FileManager:

    def __init__(self, filename):
        self.filename = filename
        self.file = None

    def __enter__(self):

        # Open the file when entering the with block.
        self.file = open(self.filename, "w")

        print("File opened successfully")

        return self.file

    def __exit__(self, exc_type, exc_value, traceback):

        # Close the file when leaving the with block.
        self.file.close()

        print("File closed successfully")

        # Do not suppress exceptions.
        return False


with FileManager("custom_file.txt") as file:

    # Write content into the file.
    file.write("Learning Custom Context Managers")

    print("Data written successfully")


# Expected Output:
# Entering the context manager
# Hello from Context Manager
# Inside the with block
# Exiting the context manager
# File opened successfully
# Data written successfully
# File closed successfully
