
# Program 250: Use Built-in os Module

# Import the os module
import os

# Get the current working directory
current_directory = os.getcwd()

# Create a new folder
folder_name = "PythonPractice"

if not os.path.exists(folder_name):
    os.mkdir(folder_name)

# Get the list of files and folders
items = os.listdir()

# Check whether the created folder exists
folder_exists = os.path.exists(folder_name)

# Display the results
print("Current Directory:", current_directory)
print("Files and Folders:", items)
print("Folder Created:", folder_exists)

# Expected Output (example):
# Current Directory: D:\PythonPractice
# Files and Folders: ['250_os_module.py', 'PythonPractice']
# Folder Created: True
