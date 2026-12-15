
# Program 68: Zigzag Star Pattern

rows = 3
columns = 13

# Outer loop controls the three rows.
for i in range(rows):

    # Inner loop controls the columns.
    for j in range(columns):

        # Print stars at specific zigzag positions.
        # Condition 1: Top row positions.
        # Condition 2: Middle row positions.
        # Condition 3: Bottom row positions.
        if (i + j) % 4 == 0 or (i == 1 and j % 4 == 0):
            print("*", end=" ")
        else:
            # Print spaces at other positions.
            print(" ", end=" ")

    # Move to the next line after each row.
    print()

# Expected Output:
# *       *       *
#   *   *   *   *
#     *       *       *
