a=int(input("Enter a number:"))
b=int(input("Enter another number:"))
for i in range (1,101):
    if a%i==0 and b%i==0:
        print("common Divisiors of entered numbers:", i)
