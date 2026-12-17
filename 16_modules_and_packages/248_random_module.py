
# Program 248: Use Built-in random Module

# Import the random module
import random

# Generate a random integer between 1 and 10
random_number = random.randint(1, 10)

# Generate a random decimal number between 0 and 1
random_decimal = random.random()

# Select a random item from a list
fruits = ["Apple", "Mango", "Banana", "Orange"]
random_fruit = random.choice(fruits)

# Shuffle the elements of a list
numbers = [1, 2, 3, 4, 5]
random.shuffle(numbers)

# Generate a random number between 1 and 100
random_value = random.randrange(1, 101)

# Display the results
print("Random Integer:", random_number)
print("Random Decimal:", random_decimal)
print("Random Fruit:", random_fruit)
print("Shuffled List:", numbers)
print("Random Range Value:", random_value)

# Expected Output (example only; actual values vary):
# Random Integer: 7
# Random Decimal: 0.456789
# Random Fruit: Mango
# Shuffled List: [3, 1, 5, 2, 4]
# Random Range Value: 65
