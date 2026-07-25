Current_Balance=27840
while True:
    print("Press option 1 to check account balance")
    print("press option 2 to check account balance")
    print("press option 3 to exit")
    option=int(input("Enter the option to proceed:"))

    if option==1:
        print("Your current Account Balance:",Current_Balance)
    elif option==2:
        deposit=float(input("Enter the Amount that you wanna deposit:"))
        Current_Balance+=deposit
        choice=input("would you like to view your balance?(y/n):").lower()
        if choice=='y':
            print(Current_Balance)
        else:
            print("-----")
    
    elif option==3:
        print("Thankyou for using this ATM")
        break
    else:
        print("no input found! for more details.. contact the branch bank")
