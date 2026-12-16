
# Program 134: Sort a Dictionary by Keys

# Create a dictionary containing fruits and their prices
fruits = {
    "Banana": 30,
    "Apple": 50,
    "Mango": 40,
    "Orange": 25
}

# Display the original dictionary
print("Original Dictionary:", fruits)

# Create an empty dictionary to store sorted items
sorted_fruits = {}

# sorted() arranges the dictionary keys in alphabetical order
# Loop through each sorted key
for key in sorted(fruits):

    # Add each key and its original value to the new dictionary
    sorted_fruits[key] = fruits[key]

# Display the sorted dictionary
print("Dictionary Sorted by Keys:", sorted_fruits)

# Expected Output:
# Original Dictionary: {'Banana': 30, 'Apple': 50, 'Mango': 40, 'Orange': 25}
# Dictionary Sorted by Keys: {'Apple': 50, 'Banana': 30, 'Mango': 40, 'Orange': 25}
