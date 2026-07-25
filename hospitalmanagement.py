class person:
    def __init__(self, name, age):
        self.name=name
        self.age=age
        
    def display_person(self):
        print("/nperson info")
        print("Name:", self.name, "Age:", self.age)
        
class Doctor(person):
    def __init__(self, name, age, department):
        self.department=department
        super().__init__(name,age)
        
    def display_dr_info(self):
        print("\nDoctor info")
        print("Department:", self.department)
        
class patient(person):
    def __init__(self, name, age, department, disease):
        self.disease=disease
        super().__init__(name, age,)

    def display_patient_info(self):
        print("\nPatient info")
        print("Disease info", self.disease)

class intern(Doctor, patient):
    def __init__(self, name, age, department, disease):
        Doctor.__init__(self, name, age, department)
        patient.__init__(self, name, age, disease)
        self.id=id

    def display_intern(self):
        print("\nIntern info")
        print("Intern ID:", self.id)

name=input("Enter the name:")
age=int(input("Enter the age:"))
department=input("Enter the department:")
disease=input("Enter the disease name:")
internID=input("Intern ID:")
m=intern(name, age, department, disease, id)
m.display_person()
m.display_dr_info()
m.display_intern()
