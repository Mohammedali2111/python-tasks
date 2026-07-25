number=int(input("Enter the number: "))
a=0
while(number!=0):
    a+=1
    number//=10
    print(a)