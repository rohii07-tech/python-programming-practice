
# Program 269: Create a Custom Iterator in Python

# Create a custom iterator class.
class MyNumbers:

    # Constructor initializes the starting and ending values.
    def __init__(self, start, end):
        self.current = start
        self.end = end

    # __iter__() returns the iterator object itself.
    def __iter__(self):
        return self

    # __next__() generates the next number.
    def __next__(self):

        # Check whether the current value is within the limit.
        if self.current <= self.end:

            # Store the current value.
            number = self.current

            # Increase the value for the next call.
            self.current += 1

            # Return the current number.
            return number

        # Stop iteration when the limit is reached.
        raise StopIteration


# Create an object of the custom iterator.
numbers = MyNumbers(1, 5)

print("Custom Iterator Output:")

# The for loop automatically calls iter() and next().
for number in numbers:
    print(number)


# Example 2: Create another iterator for even numbers.

class EvenNumbers:

    def __init__(self, start, end):
        self.current = start
        self.end = end

    def __iter__(self):
        return self

    def __next__(self):

        # Find the next even number.
        while self.current <= self.end:

            number = self.current

            # Move to the next number.
            self.current += 1

            # Return only even numbers.
            if number % 2 == 0:
                return number

        # Stop when no more even numbers are available.
        raise StopIteration


even_numbers = EvenNumbers(1, 10)

print("Even Numbers:")

for number in even_numbers:
    print(number)


# Expected Output:
# Custom Iterator Output:
# 1
# 2
# 3
# 4
# 5
# Even Numbers:
# 2
# 4
# 6
# 8
# 10
