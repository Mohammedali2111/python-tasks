class person:
    def __init__(self, name, age):
        self.name = name
        self.age = age
    def display(self):
        print("name:", self.name)
        print("age:", self.age)
class student(person):
    def __init__(self, name, age, roll, course):
        person.__init__(self, name, age)  
        self.roll = roll
        self.course = course
    def display(self):
        person.display(self)  
        print("roll no:", self.roll)
        print("couse:", self.course)
s1 = student("John", 20, 111, "Math")
s1.display()
