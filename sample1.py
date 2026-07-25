n=int(input("Enter a number: "))
if n%2==0 and  n>0:
        print("Positive Even")
elif n%2==1 and n>0:
        print("Positive Odd")    
elif n<0:
    print("Negative Nmber")  
else:
    print("Zero")