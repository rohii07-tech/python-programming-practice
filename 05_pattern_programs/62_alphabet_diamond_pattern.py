
# Program 62: Alphabet Diamond Pattern

rows = 5

# Upper half of the diamond.
for i in range(1, rows + 1):

    # Formula: spaces = rows - i
    # Spaces decrease as the pattern expands.
    spaces = rows - i

    # Print leading spaces.
    print("  " * spaces, end="")

    # Inner loop prints alphabets from A up to the current row.
    for j in range(1, i + 1):

        # Formula: chr(64 + j)
        # Converts numbers into uppercase alphabets.
        alphabet = chr(64 + j)

        # Print the alphabet.
        print(alphabet, end=" ")

    # Move to the next line.
    print()


# Lower half of the diamond.
# Start from rows - 1 to avoid repeating the middle row.
for i in range(rows - 1, 0, -1):

    # Formula: spaces = rows - i
    # Spaces increase as the pattern becomes narrower.
    spaces = rows - i

    # Print leading spaces.
    print("  " * spaces, end="")

    # Print alphabets from A up to the current row.
    for j in range(1, i + 1):

        alphabet = chr(64 + j)
        print(alphabet, end=" ")

    # Move to the next line.
    print()


# Expected Output:
#         A
#       A B
#     A B C
#   A B C D
# A B C D E
#   A B C D
#     A B C
#       A B
#         A
