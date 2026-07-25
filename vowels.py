a=input()
n=[]
vowels=['a','e','i','o','u']
print(a)
for i in a:
    if i in vowels:
        print(f"{i}:{a.count(i)}")
n.append(i)
