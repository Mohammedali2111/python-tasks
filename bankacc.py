class bank_acc:
    def __init__(self, accno, acc_holder):
        self.accno=accno
        self.acc_holder=acc_holder
    def display_acc(self):
        print("Account number:", self.accno, "Account holder name:", self.acc_holder)
class savings_acc(bank_acc):
    def __init__(self, accno, acc_holder, balance):
        super().__init__(accno, acc_holder)
        self.balance=balance
    def display_balance(self):
        super().display_acc()
        print("Account balance:", self.balance)
class online_banking(savings_acc):
    def __init__(self, accno, acc_holder, balance):
        super().__init__(accno, acc_holder, balance)
    def check_balance(self):
        super().display_balance()
        print("Balance:", self.balance)
o=online_banking("270827082708,", "Mdz,", 49000)
o.check_balance()
