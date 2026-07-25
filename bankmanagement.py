class BankAccount:
    def __init__(self):
        self.__balance = 0   

    def deposit(self, amount):
        if amount > 0:
            self.__balance += amount
            print("Deposited:", amount)
        else:
            print("Invalid amount")

    def withdraw(self, amount):
        if amount <= self.__balance:
            self.__balance -= amount
            print("Withdrawn:", amount)
        else:
            print("Insufficient balance")

    def get_balance(self):
        print("Balance:", self.__balance)


acc = BankAccount()

while True:
    print("\n1.Deposit  2.Withdraw  3.Balance  4.Exit")
    choice = int(input("Enter choice: "))

    if choice == 1:
        amt = int(input("Enter amount: "))
        acc.deposit(amt)

    elif choice == 2:
        amt = int(input("Enter amount: "))
        acc.withdraw(amt)

    elif choice == 3:
        acc.get_balance()

    elif choice == 4:
        print("Thank you")
        break

    else:
        print("Invalid choice")



