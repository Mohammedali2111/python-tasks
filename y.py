user_age=int(input("Age:"))
if not user_age<=18:
    print("Not Eligible to vote")
elif not user_age>18:
    print("Eligible to vote")
else:
    print("Invalid")
