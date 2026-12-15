
# Program 61: Alphabet Pyramid Pattern

rows = 5

# Outer loop controls the number of rows.
for i in range(1, rows + 1):

    # Formula: spaces = rows - i
    # Leading spaces decrease in every row.
    spaces = rows - i

    # Print leading spaces to align the pyramid.
    print("  " * spaces, end="")

    # Inner loop prints alphabets from A up to the current row.
    for j in range(1, i + 1):

        # Formula: chr(64 + j)
        # Converts numbers into uppercase alphabets.
        # 65 = A, 66 = B, 67 = C, and so on.
        alphabet = chr(64 + j)

        # Print the alphabet on the same line.
        print(alphabet, end=" ")

    # Move to the next line after completing each row.
    print()

# Expected Output:
#         A
#       A B
#     A B C
#   A B C D
# A B C D E
