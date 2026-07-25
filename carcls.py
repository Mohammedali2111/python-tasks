class car:
    def __init__(self, brand, colour):
        self.brand=brand
        self.colour=colour

    def show(self):
        print("Brand name:", self.brand)
        print("Colour:", self.colour)
car1=car("BMW", "Black")
car1.show()


