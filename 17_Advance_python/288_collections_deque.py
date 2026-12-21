
# Program 288: collections.deque in Python

from collections import deque

# Example 1: Create a deque

numbers = deque([10, 20, 30, 40])

print("Original Deque:", numbers)


# Example 2: Add an element at the right end

numbers.append(50)

print("After append:", numbers)


# Example 3: Add an element at the left end

numbers.appendleft(5)

print("After appendleft:", numbers)


# Example 4: Remove an element from the right end

numbers.pop()

print("After pop:", numbers)


# Example 5: Remove an element from the left end

numbers.popleft()

print("After popleft:", numbers)


# Example 6: Rotate elements to the right

numbers.rotate(1)

print("After Right Rotation:", numbers)


# Example 7: Rotate elements to the left

numbers.rotate(-2)

print("After Left Rotation:", numbers)


# Example 8: Create deque with maximum length

recent_tasks = deque([1, 2, 3], maxlen=3)

print("Original Tasks:", recent_tasks)

# Adding a new element removes the oldest element
# because the maximum length is 3.

recent_tasks.append(4)

print("Updated Tasks:", recent_tasks)


# Example 9: Extend deque with multiple elements

fruits = deque(["Apple", "Banana"])

fruits.extend(["Mango", "Orange"])

print("After extend:", fruits)

# Add multiple elements at the beginning.

fruits.extendleft(["Grapes", "Pineapple"])

print("After extendleft:", fruits)


# Example 10: Access elements using index

print("First Element:", fruits[0])
print("Last Element:", fruits[-1])


# Expected Output:
#
# Original Deque: deque([10, 20, 30, 40])
# After append: deque([10, 20, 30, 40, 50])
# After appendleft: deque([5, 10, 20, 30, 40, 50])
# After pop: deque([5, 10, 20, 30, 40])
# After popleft: deque([10, 20, 30, 40])
# After Right Rotation: deque([40, 10, 20, 30])
# After Left Rotation: deque([20, 30, 40, 10])
# Original Tasks: deque([1, 2, 3], maxlen=3)
# Updated Tasks: deque([2, 3, 4], maxlen=3)
# After extend: deque(['Apple', 'Banana', 'Mango', 'Orange'])
# After extendleft: deque(['Pineapple', 'Grapes', 'Apple', 'Banana', 'Mango', 'Orange'])
# First Element: Pineapple
# Last Element: Orange
