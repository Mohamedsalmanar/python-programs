class Account:
    def __init__(self, bal, acc):
        self.balance = bal
        self.account = acc

    def debit(self, amount):
        self.balance = self.balance - amount
        self.bal()
    
    def credit(self, amount):
        self.balance = self.balance + amount
        self.bal()

    def bal(self):
        print(f"The balance is {self.balance}")


account = Account(1000, "abcd")
account.debit(500)
account.credit(500)



