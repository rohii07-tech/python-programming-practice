
# Program 289: Multithreading Basics in Python

import threading
import time


# Example 1: Create two independent tasks.

def task_one():
    print("Task One Started")

    # Simulate a task that takes 2 seconds.
    time.sleep(2)

    print("Task One Completed")


def task_two():
    print("Task Two Started")

    # Simulate a task that takes 2 seconds.
    time.sleep(2)

    print("Task Two Completed")


# Create two separate threads.
thread1 = threading.Thread(target=task_one)
thread2 = threading.Thread(target=task_two)

print("Main Program Started")

# Start both threads.
thread1.start()
thread2.start()

# Wait until both threads finish.
thread1.join()
thread2.join()

print("Main Program Completed")


# Example 2: Pass arguments to a thread.

def greet(name):
    print(f"Hello, {name}!")


thread3 = threading.Thread(target=greet, args=("Rohini",))

thread3.start()
thread3.join()


# Example 3: Check whether a thread is alive.

def background_task():
    print("Background Task Started")

    time.sleep(2)

    print("Background Task Finished")


thread4 = threading.Thread(target=background_task)

thread4.start()

print("Is Thread Alive:", thread4.is_alive())

thread4.join()

print("Is Thread Alive After Completion:", thread4.is_alive())


# Expected Output (the order of thread messages may vary):
#
# Main Program Started
# Task One Started
# Task Two Started
# Task One Completed
# Task Two Completed
# Main Program Completed
# Hello, Rohini!
# Background Task Started
# Is Thread Alive: True
# Background Task Finished
# Is Thread Alive After Completion: False
