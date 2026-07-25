class employee:
    def __init__(self, empid, name, salary):
        self.empid=empid
        self.name=name
        self.salary=salary
    def display(self):
        print("\n Employee details",  "Employee Id:", self.empid, "Employe name:", self.name, "Salary:", self.salary)
    def bonus(self):
        if self.salary >=50000:
            print("Bonus salary:", self.salary*10/100)
        else:
            print("Bonus salary:", self.salary*5/100)
e1=employee(1, "sri", 55000)
e2=employee(2, "Ali", 54000)
e1.display()
e1.bonus()
e2.display()
e2.bonus()
