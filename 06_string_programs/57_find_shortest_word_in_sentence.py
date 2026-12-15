
# Program 57: Find the Shortest Word in a Sentence

# Take a sentence from the user.
text = input("Enter a sentence: ")

# Split the sentence into individual words.
words = text.split()

# Check whether the sentence contains any words.
if len(words) == 0:
    print("No words found in the sentence.")

else:
    # Assume the first word is the shortest word.
    shortest_word = words[0]

    # Loop through each word in the sentence.
    for word in words:

        # Compare the current word's length
        # with the shortest word's length.
        if len(word) < len(shortest_word):

            # If the current word is shorter,
            # update shortest_word.
            shortest_word = word

    # Display the shortest word.
    print("Shortest word:", shortest_word)

    # Display the number of characters.
    print("Length:", len(shortest_word))

# Expected Output 1:
# Enter a sentence: Python is very easy
# Shortest word: is
# Length: 2

# Expected Output 2:
# Enter a sentence: I love programming
# Shortest word: I
# Length: 1
