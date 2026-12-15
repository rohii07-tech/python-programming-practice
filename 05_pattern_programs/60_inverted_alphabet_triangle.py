
# Program 60: Inverted Alphabet Triangle Pattern

rows = 5

# Outer loop controls the rows.
# It starts from 5 and decreases to 1.
for i in range(rows, 0, -1):

    # Inner loop prints alphabets from A up to the current row number.
    for j in range(1, i + 1):

        # Formula: chr(64 + j)
        # Converts the number into its corresponding uppercase alphabet.
        # 65 = A, 66 = B, 67 = C, and so on.
        alphabet = chr(64 + j)

        # Print the alphabet on the same line.
        print(alphabet, end=" ")

    # Move to the next line after completing each row.
    print()

# Expected Output:
# A B C D E
# A B C D
# A B C
# A B
# A
