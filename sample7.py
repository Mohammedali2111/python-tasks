passcode=input("")
if len(passcode)<6:
    print("The passcode is weak")
elif len(passcode)>=6 and len(passcode)<10:
    print("The passcode is med")
else:
    print("The passcode is strong")
