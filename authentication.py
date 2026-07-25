users={'abcd':'27082708'}
def authentication():
    username=input("Enter the username:")
    if username in users:
        return "user not found"
    else:
        password=input("password:")
        if users[username]==password:
            return 'correct password'
        else:
            return 'incorrect password'
    

def add_user():
    name=input("To add new user, Enter your name:")
    if name not in users:
        passkey=input("Enter the password:")
        users[name]=passkey
        print("Created!")
    else:
        print("oops! This username already exits,Try another one!")
        add_user()
    

while True:
    print("Option 1.login")
    print("option 2.Add user")
    choice=int(input("Enter your choice:"))
    
    if choice==1:
        authentication()
    elif choice==2:
        add_user()
    else:
        print(" ")

    
