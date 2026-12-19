
# Multi-Account Banking Application
# Classes, Constructors, Encapsulation and Class Variables

class BankAccount:

    # Class Variables
    total_accounts = 0
    interest_rate = 5.0

    def __init__(self, account_number, name, balance=0):
        # Protected Account Number
        self._account_number = account_number

        # Private Balance (Encapsulation)
        self.__balance = balance

        self.name = name

        # Transaction History
        self.transaction_history = []

        BankAccount.total_accounts += 1

        self.transaction_history.append(
            f"Account created with balance: {balance}"
        )

    # Static Method to Validate Account Number
    @staticmethod
    def validate_account_number(account_number):
        return account_number.isdigit() and len(account_number) == 10

    # Deposit Method
    def deposit(self, amount):
        if amount <= 0:
            print("Enter a valid deposit amount!")
            return

        self.__balance += amount

        self.transaction_history.append(
            f"Deposited: {amount}"
        )

        print("Amount deposited successfully!")

    # Withdraw Method with Overdraft Protection
    def withdraw(self, amount):
        if amount <= 0:
            print("Enter a valid withdrawal amount!")
            return

        if amount > self.__balance:
            print("Insufficient balance! Overdraft not allowed.")
            return

        self.__balance -= amount

        self.transaction_history.append(
            f"Withdrawn: {amount}"
        )

        print("Amount withdrawn successfully!")

    # Check Balance
    def check_balance(self):
        print("Available Balance:", self.__balance)

    # Transfer Method
    def transfer(self, receiver, amount):
        if amount <= 0:
            print("Enter a valid transfer amount!")
            return

        if amount > self.__balance:
            print("Insufficient balance! Transfer failed.")
            return

        self.__balance -= amount
        receiver.__balance += amount

        self.transaction_history.append(
            f"Transferred {amount} to {receiver._account_number}"
        )

        receiver.transaction_history.append(
            f"Received {amount} from {self._account_number}"
        )

        print("Transfer successful!")

    # Display Transaction History
    def show_transactions(self):
        print("\nTransaction History:")

        if len(self.transaction_history) == 0:
            print("No transactions found.")
        else:
            for transaction in self.transaction_history:
                print("-", transaction)

    # Class Method to Update Interest Rate
    @classmethod
    def update_interest_rate(cls, new_rate):
        if new_rate < 0:
            print("Interest rate cannot be negative!")
        else:
            cls.interest_rate = new_rate
            print("Interest rate updated successfully!")

    # Display Account Details
    def display_details(self):
        print("\nAccount Number:", self._account_number)
        print("Account Holder:", self.name)
        print("Balance:", self.__balance)
        print("Bank Interest Rate:", BankAccount.interest_rate)


# Dictionary to Manage Multiple Accounts
accounts = {}


# Main Menu
while True:

    print("\n========== BANKING APPLICATION ==========")
    print("1. Create Account")
    print("2. Deposit Money")
    print("3. Withdraw Money")
    print("4. Check Balance")
    print("5. Transfer Money")
    print("6. View Account Details")
    print("7. Transaction History")
    print("8. Update Bank Interest Rate")
    print("9. Total Accounts")
    print("10. Exit")

    choice = input("Enter your choice: ")

    # Create Account
    if choice == "1":

        account_number = input("Enter 10-digit Account Number: ")

        if not BankAccount.validate_account_number(account_number):
            print("Invalid Account Number!")
            continue

        if account_number in accounts:
            print("Account already exists!")
            continue

        name = input("Enter Account Holder Name: ")
        balance = float(input("Enter Opening Balance: "))

        if balance < 0:
            print("Opening balance cannot be negative!")
            continue

        accounts[account_number] = BankAccount(
            account_number, name, balance
        )

        print("Account created successfully!")

    # Deposit
    elif choice == "2":

        account_number = input("Enter Account Number: ")

        if account_number in accounts:
            amount = float(input("Enter Deposit Amount: "))
            accounts[account_number].deposit(amount)
        else:
            print("Account not found!")

    # Withdraw
    elif choice == "3":

        account_number = input("Enter Account Number: ")

        if account_number in accounts:
            amount = float(input("Enter Withdrawal Amount: "))
            accounts[account_number].withdraw(amount)
        else:
            print("Account not found!")

    # Check Balance
    elif choice == "4":

        account_number = input("Enter Account Number: ")

        if account_number in accounts:
            accounts[account_number].check_balance()
        else:
            print("Account not found!")

    # Transfer Money
    elif choice == "5":

        sender_number = input("Enter Sender Account Number: ")
        receiver_number = input("Enter Receiver Account Number: ")

        if sender_number not in accounts:
            print("Sender account not found!")

        elif receiver_number not in accounts:
            print("Receiver account not found!")

        elif sender_number == receiver_number:
            print("Cannot transfer to the same account!")

        else:
            amount = float(input("Enter Transfer Amount: "))

            accounts[sender_number].transfer(
                accounts[receiver_number], amount
            )

    # Account Details
    elif choice == "6":

        account_number = input("Enter Account Number: ")

        if account_number in accounts:
            accounts[account_number].display_details()
        else:
            print("Account not found!")

    # Transaction History
    elif choice == "7":

        account_number = input("Enter Account Number: ")

        if account_number in accounts:
            accounts[account_number].show_transactions()
        else:
            print("Account not found!")

    # Update Interest Rate
    elif choice == "8":

        new_rate = float(input("Enter New Interest Rate: "))
        BankAccount.update_interest_rate(new_rate)

    # Total Accounts
    elif choice == "9":

        print("Total Bank Accounts:", BankAccount.total_accounts)

    # Exit
    elif choice == "10":

        print("Thank you for using Banking Application!")
        break

    else:
        print("Invalid Choice! Please try again.")
