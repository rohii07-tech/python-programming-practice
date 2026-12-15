
# Program 56: Find the Longest Word in a Sentence

# Take a sentence from the user.
text = input("Enter a sentence: ")

# Split the sentence into individual words.
words = text.split()

# Create an empty variable to store the longest word.
longest_word = ""

# Check whether the sentence contains any words.
if len(words) == 0:
    print("No words found in the sentence.")

else:
    # Loop through each word in the sentence.
    for word in words:

        # Compare the length of the current word
        # with the length of the longest word.
        if len(word) > len(longest_word):

            # If the current word is longer,
            # update longest_word.
            longest_word = word

    # Display the longest word.
    print("Longest word:", longest_word)

    # Display the number of characters in that word.
    print("Length:", len(longest_word))

# Expected Output 1:
# Enter a sentence: Python programming is interesting
# Longest word: interesting
# Length: 11

# Expected Output 2:
# Enter a sentence: I love Python
# Longest word: Python
# Length: 6
