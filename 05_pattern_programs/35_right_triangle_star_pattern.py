
# Program 35: Right Triangle Star Pattern

# Logic:
# Step 1: Initialize rows = 5.
#        This means we want to print 5 rows.

# Step 2: Outer loop controls the number of rows.
#        range(1, rows + 1) generates values from 1 to 5.

# Step 3: First iteration: i = 1
#        Prints 1 star.

# Step 4: Second iteration: i = 2
#        Prints 2 stars.

# Step 5: Third iteration: i = 3
#        Prints 3 stars.

# Step 6: Fourth iteration: i = 4
#        Prints 4 stars.

# Step 7: Fifth iteration: i = 5
#        Prints 5 stars.

# Formula:
# Number of stars = Current row number (i)

rows = 5

# Outer loop controls rows
for i in range(1, rows + 1):

    # Prints stars according to current row number
    print("* " * i)
