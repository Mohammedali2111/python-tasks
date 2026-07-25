a=int(input("first side:"))
b=int(input("Second side:"))
c=int(input("Third side:"))
if a+b>c and b+c>a and c+a>b:
    if a==b==c:
        print("Equilateral Triangle")
elif a==b!c or b==c!a or a==c!b:
    print("Isosceles")
elif a+b>c and b+c>a and c+a>b:
    print("Not a triangle")
else:
    print("Scalene")    

