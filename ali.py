cart = {"Rice": 60, "Sugar": 45, "Milk": 30, "Cookies": 30, "Wheat floor":70}

item = input("Enter item: ")

if item in cart:
    qty = int(input("Enter quantity: "))
    print("Added to Cart")
    print("Rate :", cart[item])
    total=cart[item] * qty
    print("Total :", total)
else:
    print("Item not available")
choice=input("Do you wanna add more? (y/n)")
if choice== "y" :
    item = input("Enter item: ")

    if item in cart:
        qty = int(input("Enter quantity: "))
        print("Added to Cart")
        print("Rate :", cart[item])
        print("Total :", total+cart[item] * qty)
    else:
        print("Item not available")
else:
    print("Thankyou visit again!")

