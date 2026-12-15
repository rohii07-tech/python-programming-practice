
# Program 36: Inverted Star Pattern

# Logic:
# Step 1: Initialize rows = 5.
#        We want to print 5 rows.

# Step 2: Outer loop controls the rows.
#        range(rows, 0, -1) generates:
#        5, 4, 3, 2, 1

# Step 3: First iteration: i = 5
#        Prints 5 stars.

# Step 4: Second iteration: i = 4
#        Prints 4 stars.

# Step 5: Third iteration: i = 3
#        Prints 3 stars.

# Step 6: Fourth iteration: i = 2
#        Prints 2 stars.

# Step 7: Fifth iteration: i = 1
#        Prints 1 star.

# Formula:
# Number of stars = Current row value (i)
# Decrement = -1

rows = 5

# Outer loop controls rows in descending order
for i in range(rows, 0, -1):

    # Print stars according to current row value
    print("* " * i)
