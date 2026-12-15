
# Program 66: Plus (+) Star Pattern

rows = 5

# Calculate the middle position.
# Since rows = 5, the middle index is 2.
middle = rows // 2

# Outer loop controls the rows.
for i in range(rows):

    # Inner loop controls the columns.
    for j in range(rows):

        # Condition 1: i == middle prints the horizontal line.
        # Condition 2: j == middle prints the vertical line.
        # If either condition is true, print a star.
        if i == middle or j == middle:
            print("*", end=" ")
        else:
            # Print spaces at all other positions.
            print(" ", end=" ")

    # Move to the next line after completing each row.
    print()

# Expected Output:
#     *
#     *
# * * * * *
#     *
#     *
