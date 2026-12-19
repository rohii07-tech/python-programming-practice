
# Program 286: collections.Counter in Python

# Import Counter from the collections module.
from collections import Counter


# Example 1: Count elements in a list.

numbers = [1, 2, 2, 3, 3, 3, 4, 4, 4, 4]

# Counter counts the frequency of each number.
number_count = Counter(numbers)

print("Number Frequency:", number_count)


# Example 2: Count characters in a string.

text = "banana"

# Counter counts how many times each character appears.
character_count = Counter(text)

print("Character Frequency:", character_count)


# Example 3: Count words in a list.

words = ["Python", "Java", "Python", "C++", "Java", "Python"]

word_count = Counter(words)

print("Word Frequency:", word_count)


# Example 4: Access the count of a specific element.

print("Python Count:", word_count["Python"])
print("Java Count:", word_count["Java"])


# Example 5: Find the most common elements.

fruits = ["Apple", "Banana", "Apple", "Mango",
          "Banana", "Apple", "Orange", "Banana"]

fruit_count = Counter(fruits)

# most_common(2) returns the two most frequent elements.
print("Top Two Fruits:", fruit_count.most_common(2))


# Example 6: Update Counter values.

colors = Counter(["Red", "Blue", "Red"])

# Update adds new occurrences to existing counts.
colors.update(["Green", "Red", "Blue"])

print("Updated Color Count:", colors)


# Expected Output:

# Number Frequency: Counter({4: 4, 3: 3, 2: 2, 1: 1})
# Character Frequency: Counter({'a': 3, 'n': 2, 'b': 1})
# Word Frequency: Counter({'Python': 3, 'Java': 2, 'C++': 1})
# Python Count: 3
# Java Count: 2
# Top Two Fruits: [('Apple', 3), ('Banana', 3)]
# Updated Color Count: Counter({'Red': 3, 'Blue': 2, 'Green': 1})
