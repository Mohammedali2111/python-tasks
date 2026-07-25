n=int(input("Enter the attendance percentile: "))
medical=bool(input("have medical proof:"))
if n>=75:
    print("you are under eligible category")
else:
    if n<75 and medical==yes:
        print("You are under eligibible category")
    else:
        print("Not eligible")