
# Program 55: Reverse the Words in a Sentence

# Take a sentence from the user.
text = input("Enter a sentence: ")

# Split the sentence into individual words.
words = text.split()

# Create an empty string to store the reversed sentence.
result = ""

# Loop through the words in reverse order.
for i in range(len(words) - 1, -1, -1):

    # Add the current word to the result.
    result = result + words[i] + " "

# Remove the extra space at the end.
result = result.strip()

# Display the reversed sentence.
print("Reversed sentence:", result)

# Expected Output 1:
# Enter a sentence: Python is easy
# Reversed sentence: easy is Python

# Expected Output 2:
# Enter a sentence: I love programming
# Reversed sentence: programming love I
