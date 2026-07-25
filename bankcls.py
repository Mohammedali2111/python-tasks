class bankacc:
    def __init__(self, name, balance):
        self.name=name
        self.balance=balance
    def showbalance(self):
        print("customer name:", self.name, "current balance:", self.balance)
b=bankacc('mdz', 27800)
b.showbalance()
