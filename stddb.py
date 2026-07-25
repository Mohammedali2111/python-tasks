print("STUDENT DATABASE")
names=["Ali", "Praveen", "Bilal", "Jaga", "Riyas", "Vish", "Ganesh", "Sudharshan", "Ranjith", "Tanush"]
departments=["CSE","BME","CSBS","BME","ECE","AIDS","CSE","AIML","CSE","ECE"]
reg_nos=["X100","X101","X102","X103","X104","X105","X106","X107","X108","X109","X110"]
GPAs=['8.96','9.65','9.3','7.8','8.2','8.5','7.2','7','6.8','7.8']
for i in range(len(names)):
    print(f"Student Name: [{names[i]}], Department: [{departments[i]}], Register Number: [{reg_nos[i]}], CGPA: [{GPAs[i]}]")
