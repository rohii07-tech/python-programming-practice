
# Program 40: Count Vowels and Consonants in a String

# Take a string input from the user.
text = input("Enter a string: ")

# Convert the string into lowercase.
# This makes uppercase and lowercase letters easier to compare.
text = text.lower()

# Create a variable to count vowels.
vowels = 0

# Create a variable to count consonants.
consonants = 0

# Store all five vowels in a string.
vowel_letters = "aeiou"

# Loop through each character in the string.
for char in text:

    # Check whether the character is an alphabet.
    if char.isalpha():

        # Check whether the character is a vowel.
        if char in vowel_letters:
            vowels = vowels + 1

        # If it is an alphabet but not a vowel, it is a consonant.
        else:
            consonants = consonants + 1

# Display the final counts.
print("Total vowels:", vowels)
print("Total consonants:", consonants)

# Expected Output:
# Enter a string: Hello World
# Total vowels: 3
# Total consonants: 7
