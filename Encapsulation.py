class ATM:
    def __init__ (self,balance):
        self.__balance = balance
    def deposit(self,amount):
        self.__balance+=amount
        print(f"Deposited:{amount}.New balance:{self.__balance}")
    def withdraw(self,amount):
        if amount<=self.__balance:
            self.__balance-=amount
            print(f"Withdraw:{amount}.New balance:{self.__balance}")
        else:
            print("Insufficient balance")
atm = ATM(2000)
atm.deposit(500)
atm.withdraw(300)

#HomeWork
class BankAccount:
    def __init__(self,account_number,balance):
        self.__account_number = account_number
        self.__balance = balance
    def check_balance(self):
        print(self.__balance)
    def deposit(self,amount):
        if amount>0:
            self.__balance += amount
            print(f"Deposited:{amount}.New_Balance={self.__balance}")
        else:
            print("Invalid deposit amount.")
    def withdraw(self,amount):
        if amount<=self.__balance and amount>0:
            self.__balance -= amount
            print(f"Withdrawed:{amount}.New_Balance:{self.__balance}.")
        else:
            print("Insufficient Balance.")
account = BankAccount(123456789,10000)
account.check_balance()
account.deposit(100)
account.withdraw(50000)