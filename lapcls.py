class laptop:
    def __init__(self, brand, RAM):
        self.brand=brand
        self.RAM=RAM
    def display(self):
        print("Laptop brand:", self.brand)
        print("Laptop's RAM:", self.RAM)
l1=laptop("lenovo", 16)
l2=laptop("HP", 8)
l1.display()
l2.display()
