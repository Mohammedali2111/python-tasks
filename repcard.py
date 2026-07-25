class student:
    def __init__(self, stdname, rollno, marks):
        self.stdname=stdname
        self.rollno=rollno
        self.marks=marks
    def display(self):
        print(self.stdname, self.rollno, self. marks)

        if self.marks >=50:
            print("Pass")
        elif self.marks <50:
            print("fail")
        else:
            print("No marks granted")
stdname=input("Enter the name:")
rollno=int(input("Enter the roll no:"))
marks=int(input("Enter the marks:"))
s1=student(stdname, rollno, marks)

stdname=input("Enter the name:")
rollno=int(input("Enter the roll no:"))
marks=int(input("Enter the marks:"))
s2=student(stdname, rollno, marks)

stdname=input("Enter the name:")
rollno=int(input("Enter the roll no:"))
marks=int(input("Enter the marks:"))
s3=student(stdname, rollno, marks)
s1.display()
s2.display()
s3.display()
