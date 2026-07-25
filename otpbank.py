class bank:
    def __init__(self, username, password, balance):
        self.username=username
        self.password=password
        self.balance=balance
        self.otp=2708

    def login(self, u, p):
        if u==self.username and p==self.passsord:
            print("Login success")
            return True
        else:
            print("Access denied")
            return False
    def verify_otp(self, otp):
        if otp==self.otp:
            print("Done")
        else:
            print("failed")
    def show_balance(self):
        print("your balance:", self.balance)
    def withdraw(self, amount):
        if amount <= self.balance:
            self.balance=self.balance-amount
            print("withdraw:", amount)
            print("balance:", self.balance)
        else:
            print("No balance")
u=input("Enter the username:")
p=input("Enter the password:")
balance=int(input("Enter the balance:")
            
