
# Program 192: Instance Method with Parameters

# Define a class named BankAccount
class BankAccount:

    # Constructor to initialize account details
    def __init__(self, name, balance):

        # Initialize instance attributes
        self.name = name
        self.balance = balance

    # Instance method with an additional parameter
    def deposit(self, amount):

        # Add the deposit amount to the current balance
        self.balance = self.balance + amount

        # Display the deposited amount
        print("Deposited Amount:", amount)

        # Display the updated balance
        print("Updated Balance:", self.balance)


# Create a bank account object
account1 = BankAccount("Rohini", 5000)

# Display account holder and initial balance
print("Account Holder:", account1.name)
print("Initial Balance:", account1.balance)

# Call the deposit method and pass 2000 as the amount
account1.deposit(2000)


# Expected Output:
# Account Holder: Rohini
# Initial Balance: 5000
# Deposited Amount: 2000
# Updated Balance: 7000
