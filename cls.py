class book:
    def display(self):
        print("Author of the book:Md")
b1=book()
b1.display()


class dog:
    def bark(self):
        print("Dog is barking")
dog1=dog()
dog1.bark()


class student:
    def __init__(self, name, age):
        self.name=name
        self.age=age
        
    def show(self):
        print("name:", self.name)
        print("age:",self.age)
s1=student("xyz",20)
s1.show()


class car:
    def __init__(self, brand, colour):
        self.brand=brand
        self.colour=colour

    def show(self):
        print("Brand name:", self.brand)
        print("Colour:", self.colour)
car1=car("BMW", "Black")
car1.show()
