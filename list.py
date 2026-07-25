checked_elements = []

while True:
    listl = [int(x) for x in input("Enter exactly 20 numbers separated by space: ").split()]

    if len(listl) == 20:
        break
    else:
        print("enter exactly 20 numbers.")

print(listl)

for i in listl:
    if i not in checked_elements:
        print(f"{i}: {listl.count(i)}")
        checked_elements.append(i)
