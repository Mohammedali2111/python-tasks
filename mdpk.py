FILE_NAME = "students.txt"

while True:
    print("\n--- STUDENT SYSTEM ---")
    print("1. Add | 2. View | 3. Update | 4. Remove | 5. Exit")
    choice = input("Enter choice (1-5): ").strip()

    try:
        if choice == "1":
            roll = int(input("Roll No: "))
            name = input("Name: ")
            dept = input("Department: ")
            mark = input("Mark: ")
            
            with open(FILE_NAME, "a") as file:
                file.write(f"{roll},{name},{dept},{mark}\n")
            print("Added successfully!")

        elif choice == "2":
            with open(FILE_NAME, "r") as file:
                print("\nRoll | Name | Dept | Mark")
                print("-" * 30)
                for line in file:
                    print(line.strip().replace(",", " | "))

        elif choice in ["3", "4"]:
            roll_to_find = input("Enter Roll No: ")
            records = []
            found = False

            with open(FILE_NAME, "r") as file:
                for line in file:
                    data = line.strip().split(",")
                    if data[0] == roll_to_find:
                        found = True
                        if choice == "3":  # Update
                            name = input("New Name: ")
                            dept = input("New Dept: ")
                            mark = input("New Mark: ")
                            records.append(f"{roll_to_find},{name},{dept},{mark}\n")
                        else:  
                            print("Record removed!")
                    else:
                        records.append(line)

            if found:
                with open(FILE_NAME, "w") as file:
                    file.writelines(records)
                if choice == "3": print("Updated successfully!")
            else:
                print("Roll number not found.")
 
        elif choice == "5":
            print("!!!")
            break
        else:
            print("Invalid choice. Try again.")

    except FileNotFoundError:
        print("No records found yet. Try adding a student first!")
    except IOError:
        print("Error: Could not access the file.")
    except ValueError:
        print("Enter the correct input")
