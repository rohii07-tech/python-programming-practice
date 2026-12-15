
# Program 47: Left-Aligned Inverted Triangle Star Pattern

rows = 5

# Outer loop controls the number of rows.
# It starts from 1 and continues up to 5.
for i in range(1, rows + 1):

    # Formula: stars = total rows - current row number + 1
    # Stars decrease by 1 in every new row.
    stars = rows - i + 1

    # Print the stars in the current row.
    print("* " * stars)

# Expected Output:
# * * * * *
# * * * *
# * * *
# * *
# *
