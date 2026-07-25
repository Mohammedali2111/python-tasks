l1=[32,27,278,327]
largest=l1[0]
smallest=l1[0]
for i in l1:
    if i>largest:
        largest=i
    if i<smallest:
        smallest=i
print("largest among the list:", largest)
print("smallest among the list:", smallest)
