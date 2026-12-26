class Customer:
    def __init__(self, name, surname, tc_identification, phone):
        self.name = name
        self.surname = surname
        self.tc_identification = tc_identification
        self.phone = phone
    def display_information(self):
        print("Name:", self.name)
        print("Surname:", self.surname)
        print("TC Identification:", self.tc_identification)
        print("Phone:", self.phone)
class Account:
    def __init__(self, customer, account_number, balance):
        self.customer = customer
        self.account_number = account_number
        self.balance = balance
    def deposit(self, amount):
        self.balance += amount
        print("Deposited:", amount)
    def money_check(self, amount):
        if self.balance >= amount:
            self.balance -= amount
            print("Withdrawn:", amount)
        else:
            print("Insufficient balance!")
    def display_balance(self):
        print("Current Balance:", self.balance)
        # Create customer
customer1 = Customer("Ahmet", "Yilmaz", "12345678901", "0612345678")

# Display customer information
customer1.display_information()

# Create bank account
account1 = Account(customer1, "NL123456789", 500)

# Display account information
print("Account Number:", account1.account_number)

# Deposit money
account1.deposit(200)

# Withdraw money
account1.money_check(100)

# Display final balance
account1.display_balance()