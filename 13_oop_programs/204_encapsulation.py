
# Program 204: Encapsulation in Python

# Create a class named BankAccount
class BankAccount:

    # Constructor
    def __init__(self, balance):

        # Private attribute
        self.__balance = balance

    # Method to deposit money
    def deposit(self, amount):

        # Check whether the amount is positive
        if amount > 0:

            # Add amount to the private balance
            self.__balance += amount

            print("Amount Deposited:", amount)

        else:
            print("Invalid deposit amount")

    # Method to withdraw money
    def withdraw(self, amount):

        # Check whether the withdrawal amount is valid
        if amount > 0 and amount <= self.__balance:

            # Subtract amount from the private balance
            self.__balance -= amount

            print("Amount Withdrawn:", amount)

        else:
            print("Invalid withdrawal amount")

    # Method to display balance
    def display_balance(self):

        # Access private attribute inside the class
        print("Current Balance:", self.__balance)


# Create an object of BankAccount
account = BankAccount(5000)

# Display initial balance
account.display_balance()

# Deposit money
account.deposit(2000)

# Withdraw money
account.withdraw(1000)

# Display final balance
account.display_balance()


# Expected Output:
# Current Balance: 5000
# Amount Deposited: 2000
# Amount Withdrawn: 1000
# Current Balance: 6000
