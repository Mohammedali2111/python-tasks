marks=int(input("Enter the marks: "))
income=int(input("Enter the annual Income: "))
sportsquota=input("sports quota? Yes/No:")
if (marks>=85 and income<300000) or (sportsquota=="Yes"):
    print("Eligible for scholarship")
else:
    print("Not eligible")