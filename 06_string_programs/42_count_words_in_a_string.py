
# Program 42: Count Words in a String

# Take a sentence as input from the user.
text = input("Enter a sentence: ")

# Remove extra spaces from the beginning and end.
text = text.strip()

# Initialize the word counter.
count = 0

# Check whether the input is empty.
if text == "":
    count = 0

else:
    # Split the sentence into individual words.
    words = text.split()

    # Loop through each word.
    for word in words:

        # Increase the count for every word.
        count = count + 1

# Display the total number of words.
print("Total words:", count)

# Expected Output 1:
# Enter a sentence: Python is easy to learn
# Total words: 5

# Expected Output 2:
# Enter a sentence: Hello World
# Total words: 2

# Expected Output 3:
# Enter a sentence:
# Total words: 0
