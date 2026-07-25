print("**E CART**")
inventory={'shirt':859, 'jean':1299, 'belt':649, 'shoe':1399, 'bag':789, 'coolers':899}
item = input("Enter new product: ")
rate = int(input("Enter its rate: "))

inventory[item] = rate
print("Products in Cart:")
for i in inventory:
    print(i, ":", inventory[i])
total=0
for price in inventory.values():
    total=total+price
print(" Total Rate:", total)
