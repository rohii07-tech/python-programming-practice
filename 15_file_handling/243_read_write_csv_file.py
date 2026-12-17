
# Program 243: Read and Write CSV Files

# Import the csv module
import csv

# Specify the CSV file name
file_name = "students.csv"

# Open the CSV file in write mode
with open(file_name, "w", newline="") as file:

    # Create a CSV writer object
    writer = csv.writer(file)

    # Write column headings
    writer.writerow(["Name", "Age", "City"])

    # Write student records
    writer.writerow(["Rohini", 25, "Pune"])
    writer.writerow(["Priya", 24, "Mumbai"])
    writer.writerow(["Amit", 26, "Delhi"])

# Display writing success message
print("CSV file created successfully!")

# Open the CSV file in read mode
with open(file_name, "r", newline="") as file:

    # Create a CSV reader object
    reader = csv.reader(file)

    # Display CSV file content
    print("\nCSV File Content:")

    # Read each row one by one
    for row in reader:

        # Display the current row
        print(row)

# Expected Output:
# CSV file created successfully!
#
# CSV File Content:
# ['Name', 'Age', 'City']
# ['Rohini', '25', 'Pune']
# ['Priya', '24', 'Mumbai']
# ['Amit', '26', 'Delhi']
