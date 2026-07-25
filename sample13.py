n=int(input())
for n in range (1, n+1):
    if n%2==0:
        if n%3==0:
            print("X")
    elif n%4==0:
        continue
    elif n%6==0:
        break
    else:
        print(n)