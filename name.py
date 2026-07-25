file=open("file.txt", "r")
a=file.read()
print(a)
file.close()

file2=open("file2.txt", "a")
file2.write(a)
file2.close()