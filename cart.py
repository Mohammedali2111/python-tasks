I=['shirt','shoe','belt']
R=['899','1299','499']
cart=[]
print("Enter option 1 to select the item to buy")
print("Enter option 2 to view the cart")
print("Enter option 3 to calculate the bill")
print("Enter option 4 to remove the items from the cart")
print("Enter option 5 to exit")
while True:
    option=int(input("Enter the option to proceed:"))
    if option==1:
        items=input("Enter the item:")
        if items in I:
            cart.append(items)
        else:
            print(" ")
    elif option==2:
        print(cart)
    elif option==3:
        price=0
        for i in cart:
            if i in I:
                index=I.index(i)
                price += R[index]
        print("Total amount to pay:", price)
    elif option==4:
        remove_item=input("Enter item to remove:")
        cart.remove(remove_item)
        print(cart)

    elif option==5:
        print("No more steps! EXIT")
        break
    else:
        print("Try again! and provide correct input to proceed")
                           
