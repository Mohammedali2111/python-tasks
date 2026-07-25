secret_no=278

for i in range(3,0,-1):
    print(f"You have only {i} chances")
    num=int(input("Enter the correct number:"))
    if num==secret_no:
        print("found correct match")
        break
    elif num>secret_no:
        print("Too High!!")
    else:
        print("Too Low")
print("Game over!")
