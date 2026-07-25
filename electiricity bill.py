a='electricity bill'
print(f"{a.title()}")
Name=input("username:")
Address=input("User Address:")
MobileNo=int(input("User contact no:"))
used_units = float(input())
if used_units <=100:
    print("No Bill")
elif used_units >100 and used_units <=500:
    print("Bill Amount:", used_units*5)
elif used_units >500 and used_units <=1000:
    print("Bill Amount:", used_units*10)
elif used_units >1000 and used_units <=1500:
    print("Bill Amount:", used_units*15)
else:
    print("Bill Amount:", used_units*20)
