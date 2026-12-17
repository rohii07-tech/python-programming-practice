
# Program 251: Use Built-in sys Module

# Import the sys module
import sys

# Get the Python version
python_version = sys.version

# Get the Python executable location
python_executable = sys.executable

# Get the command-line arguments
arguments = sys.argv

# Get the number of command-line arguments
argument_count = len(sys.argv)

# Display the results
print("Python Version:", python_version)
print("Python Executable:", python_executable)
print("Command Line Arguments:", arguments)
print("Argument Count:", argument_count)

# Expected Output (example; version and paths vary):
# Python Version: 3.12.10 (...)
# Python Executable: C:\Python312\python.exe
# Command Line Arguments: ['251_sys_module.py']
# Argument Count: 1
