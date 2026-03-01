


class Person:
    def __init__(self):
        self.customer_name = ""
        self.account_no =""
        self.account_branch = ""
    def addCustomer(self):
        self.customer_name = input("Enter your name: ")
        self.account_no = input("Enter your account number: ")
        self.account_branch = input("Enter your account branch: ")

class Bank(Person):
    def __init__(self):
        super().__init__()
        self.bank_balance = 200
        self.transaction_cost = 36        
    def deposit(self):
        self.amount = float(input("Enter the amount to deposit: "))
        self.bank_balance += self.amount
        print(f"You have succesfully deposited sh{self.amount} in your account. New balance: {self.bank_balance}")
        print()

    def withdraw(self):
        self.amount = float(input("Enter amount to withdraw: "))
        if (self.bank_balance - self.transaction_cost) < 200:
            print("Transaction failed. You can't withdraw when balance is less than 200")
            print()
        else:
            self.bank_balance -= (self.transaction_cost + self.amount)
            print(f"You have succesfully withdrawn sh{self.amount} in your account. Sh{self.transaction_cost} was the transaction cost")
            print(f"New balance: {self.bank_balance}")
            print()
    
    def check_balance(self):
        print(f"Your balance is sh{self.bank_balance}")
        self.bank_balance -= self.transaction_cost
        print(f"Your account balance is sh{self.bank_balance} after sh{self.transaction_cost} was deducted for transaction cost")
        print()
    
    def exit_menu(self):
        print(f"Goodbye!")
        exit()

customer = Bank()

while True:
    print("Bank Application")
    print("1. Register")
    print("2. Deposit")
    print("3. Withdraw")
    print("4. Check Balance")
    print("5. Exit")

    
    choice = int(input("Welcome. Choose your required option (1-5): "))
    
    match choice:
        case 1:            
            customer.addCustomer()
            print(f"Welcome, {customer.customer_name}")
            print()
        case 2:
            customer.deposit()
            print()
        case 3:
            customer.withdraw()
            print()
        case 4:
            customer.check_balance()
            print()
        case 5:
            customer.exit_menu()
        case _:
            print("Incorrect choice entered. Please try again")








        

