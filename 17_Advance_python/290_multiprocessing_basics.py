
# Program 290: Multiprocessing Basics in Python

import multiprocessing
import os
import time


# Example 1: Create two independent processes.

def task_one():
    print("Task One Started")
    print("Task One Process ID:", os.getpid())

    time.sleep(2)

    print("Task One Completed")


def task_two():
    print("Task Two Started")
    print("Task Two Process ID:", os.getpid())

    time.sleep(2)

    print("Task Two Completed")


# Main function
def main():

    print("Main Program Started")
    print("Main Process ID:", os.getpid())

    # Create two separate processes.
    process1 = multiprocessing.Process(target=task_one)
    process2 = multiprocessing.Process(target=task_two)

    # Start both processes.
    process1.start()
    process2.start()

    # Wait for both processes to finish.
    process1.join()
    process2.join()

    print("Main Program Completed")


# Example 2: Pass arguments to a process.

def greet(name):
    print(f"Hello, {name}!")
    print("Greeting Process ID:", os.getpid())


# Protect process creation with the main guard.
if __name__ == "__main__":

    main()

    process3 = multiprocessing.Process(
        target=greet,
        args=("Rohini",)
    )

    process3.start()
    process3.join()


# Expected Output (process IDs and message order will vary):
#
# Main Program Started
# Main Process ID: [Main Process ID]
# Task One Started
# Task One Process ID: [Process ID 1]
# Task Two Started
# Task Two Process ID: [Process ID 2]
# Task One Completed
# Task Two Completed
# Main Program Completed
# Hello, Rohini!
# Greeting Process ID: [Process ID 3]
