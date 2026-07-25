inventory={"Book":75, "Juice":20, "Icecream":55, "shoe":875}
print("high cost item:", max(inventory))
total=0
for price in inventory.values():
    total=total+price
print("Rate", total)
