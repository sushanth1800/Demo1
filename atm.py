class ATM:
    def __init__(self,balance):
        self.balance=balance
    def withdraw(self,amount):
        if amount<=self.balance:
            self.balance-=amount
            print("Amount withdrawn. Current balance:",self.balance)
        else:
            print("Insufficient balance")
a=ATM(1000)
a.withdraw(500)
a.withdraw(600)