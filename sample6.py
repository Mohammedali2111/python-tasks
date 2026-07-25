x=int(input("Enter the number: "))
y=int(input("Enter another number: "))
z=input("Enter your choice: ")
if z=="+":
    print("Addition: ", x+y)
elif z=="-":
    print("Subtraction: ", x-y)
elif z=="*":
    print("Multiplication: ", x*y)
elif z=="/":
    print("Division: ", x/y)
else:
    print("Run again!")