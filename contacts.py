contacts={}
def add_contacts():
    name=input("Enter the name:")
    number=int(input("Enter the mobile number:"))
    contacts[name]=number
    print("Contact added!")

def search_contact():
    name=input("Enter name to seatch:")
    if name in contacts:
        print("Mobile Number:", contacts[name])
    else:
        print("Not found!!")

def update_contact():
    name=input("Enter name to update:")
    if name in contacts:
        new_number=int(input("Enter new number:"))
        contacts[name]=new_number
        print("contact updated!")
    else:
        print("name not found!")

def delete_contact():
    name=input("Enter name to delete:")
    if name in contacts:
        del contacts[name]
        print("Deleted!")
    else:
        print("Not found!")

def contacts_list():
    if len(contacts)==0:
        print("Empty contacts")
    else:
        print("Contact list")
        for name, number in contacts.items():
            print(name, ':', number)

while True:
    print("CONTACTS")
    print("choice 1. Add contact")
    print("choicce 2. Search contact")
    print("choice 3. update contact")
    print("choice 4. Delete contact")
    print("choice 5. view all contacts")
    print("choice 6. Exit")

    choice=int(input("Enter your choice:"))

    if choice==1:
        add_contacts()
    elif choice==2:
        search_contact()
    elif choice==3:
        update_contact()
    elif choice==4:
        delete_contact()
    elif choice==5:
        contacts_list()
    elif choice==6:
        print(" ")
        break
    else:
        print("Invalid choice!")
