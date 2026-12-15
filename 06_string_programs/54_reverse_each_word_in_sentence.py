
# Program 54: Reverse Each Word in a Sentence

# Take a sentence from the user.
text = input("Enter a sentence: ")

# Split the sentence into individual words.
words = text.split()

# Create an empty string to store the final result.
result = ""

# Loop through each word in the list.
for word in words:

    # Reverse the current word using slicing.
    reversed_word = word[::-1]

    # Add the reversed word to the result.
    result = result + reversed_word + " "

# Remove the extra space at the end.
result = result.strip()

# Display the final sentence.
print("Reversed words:", result)

# Expected Output 1:
# Enter a sentence: Python is easy
# Reversed words: nohtyP si ysae

# Expected Output 2:
# Enter a sentence: Hello World
# Reversed words: olleH dlroW
