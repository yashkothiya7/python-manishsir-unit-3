# Create a Bank class with two variables Name and
# Balance. Implement a constructor to initialize the
# variable. Also implement deposit and withdrawal using
# instance methods

class bank:
    def __init__(self,name,balance):
        self.name = name
        self.balance = balance

    def deposit(self,amount):
        self.balance += amount
        print(f"{amount} successfully deposited.")

    def withdraw(self,amount):
        if amount <= self.balance:
            self.balance -= amount
            print(f"{amount} withdrawl successfull.")
        else:
            print("insufficient balance!")

    def show(self):
        print("user name:",self.name)
        print("balance :", self.balance)

bank1 = bank("yash", 10000)
bank1.show()

bank1.deposit(5000)
bank1.show()

bank1.withdraw(2000)
bank1.show()