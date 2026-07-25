#create the class name employee storing emp name, empid, salary, dep | method named display to print employee details, use for loop to ask use how many employee they want to enter store each object in a lis




class Employee:
    def __init__(self, name, empid, salary, dep):
        self.name=name
        self.empid=empid
        self.salary=salary
        self.dep=dep
    def display(self):
        print(self.name, self.empid, self.salary, self.dep)
n=int(input("Enter the no of employees to enter:"))
emp=[]
for i in range(n):
      empid=input("Enter the Employee ID:")
      name= input("Enter the Employee name:")
      salary=int(input("Enter the salary:"))
      dep=input("Enter the department:")
      e=Employee(empid, name, salary, dep)
      emp.append(e)
print("            Employee Details              ")
for i in emp:
    i.display()
      
