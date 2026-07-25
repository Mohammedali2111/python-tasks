class UserLogin:
    def login(self, u, p):
        if u == "customer" and p == "food1234":
            print("Login Success")
            return True
        print("Login Failed")
        return False


class FoodOrder:
    menu = {"pizza": 250, "burger": 299, "sandwich": 69, "drinks":49}

    def __init__(self):
        self.orders = {}

    def place_order(self, food, quantity):
        if food in self.menu:
            if food in self.orders:
                self.orders[food] += quantity
            else:
                self.orders[food] = quantity
            print(f"Added {quantity} {food}(s) to your order.")
        else:
            print("Food not available")

    def get_total(self):
        total = 0
        for food, quantity in self.orders.items():
            total += self.menu[food] * quantity
        return total


class FoodDelivery(UserLogin, FoodOrder):
    def __init__(self):
        super().__init__()

    def generate_bill(self):
        if not self.orders:
            print("No items ordered yet.")
            return
        print("\nBILL")
        for food, quantity in self.orders.items():
            print(f"{food.capitalize()} x {quantity} = {self.menu[food] * quantity}")
        print("Total:", self.get_total())


d = FoodDelivery()

logged = False

while True:
    print("\n1.Login")
    print("2.Place Order")
    print("3.Generate Bill")
    print("4.Exit")

    ch = int(input("Enter choice: "))

    if ch == 1:
        logged = d.login(input("Username: "), input("Password: "))

    elif ch == 2:
        if logged:
            food = input("Food: ")
            quantity = int(input("Quantity: "))
            d.place_order(food, quantity)
        else:
            print("Please login first.")

    elif ch == 3:
        if logged:
            d.generate_bill()
        else:
            print("Please login first.")

    elif ch == 4:
        print("Thank You!")
        break

    else:
        print("Invalid Choice")

