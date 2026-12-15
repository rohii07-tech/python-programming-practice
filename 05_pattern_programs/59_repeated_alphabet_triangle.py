
# Program 59: Repeated Alphabet Triangle Pattern

rows = 5

# Outer loop controls the number of rows.
for i in range(1, rows + 1):

    # Convert the current row number into an alphabet.
    # Formula: chr(64 + i)
    # 65 = A, 66 = B, 67 = C, 68 = D, 69 = E.
    alphabet = chr(64 + i)

    # Inner loop repeats the same alphabet in the current row.
    for j in range(1, i + 1):

        # Print the current row's alphabet.
        print(alphabet, end=" ")

    # Move to the next line after completing each row.
    print()

# Expected Output:
# A
# B B
# C C C
# D D D D
# E E E E E
