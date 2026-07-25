class customer:
    def __init__(self, name, mobile):
        self.name = name
        self.mobile = mobile

    def show(self):
        print("Name:", self.name)
        print("Mobile", self.mobile)
class order(customer):
    def __init__(self, name, mobile, prod, qty, price):
        super().__init__(name, mobile)
        self.prod=prod
        self.qty = qty
        self.price = price
    def bill(self):
        total = self.qty * self.price
        print("product:", self.prod)
        print("quantity:", self.qty, "x", self.price)
        print("total:", total)
        return total
class payment(order):
    def pay(self, total):
        if total > 0:
            print(" success")
        else:
            print("failed")
name = input("enter name: ")
mobile = input("enter mobile: ")
product = input("enter product: ")
qty = int(input("enter qty: "))
price = float(input("enter price: "))
c = payment(name, mobile, product, qty, price)
print("\ncustomer details:")
c.show()
print("\nBill Details:")
t = c.bill()
print("\nPayment Status:")
c.pay(t)
