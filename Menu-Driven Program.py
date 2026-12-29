#1st Menu-Driven Program
def menu():
    print("----------Simple Calculator----------")
    print("1.Add\n2.Subtract\n3.Multiply\n4.Division\n5.Exit")
while True:
    menu()
    choice = int(input("Enter you choice:"))
    if choice in [1,2,3,4]:
        try:
            a = int(input("Enter 1st number:"))
            b = int(input("Enter 2nd number:"))
        except ValueError:
            print("Invalid Input. Try again!")
            continue
    if choice == 1:
        print("Result:",a+b)
    elif choice == 2:
        print("Result:",a-b)
    elif choice == 3:
        print("Result:",a*b)
    elif choice == 4:
        print("Result:",a//b)
    elif choice == 5:
        print("Quiting...Goodbye!")
        break
    else:
        print("Invalid Input.Try Again!")

#2nd Menu-Driven Program
def menu():
    print("#-#-#-#-# BANKING SYSTEM #-#-#-#-#")
    print("1.Check_Balance")
    print("2.Deposit_Money")
    print("3.Withdraw_Money")
    print("4.Exit")
balance = 0
while True:
    menu()
    choice = int(input("Enter the Choice:"))
    if choice == 1:
        print("Balance:", balance)
    elif choice == 2:
        amount = int(input("Enter the amount to deposit:"))
        balance += amount
        print("Deposited:",amount,"Net_Balance:",balance)
    elif choice == 3:
        amount = int(input("Enter the amount to withdraw:"))
        balanace -= amount
        print("Withdrew:",amount,"Net_Balance:",balance)
    elif choice == 4:
        print("Exiting the program...Thank you for visiting!")
        break
    else:
        print("Invalid Input.Try Again!")
        continue

#3rd Menu-Driven Program
def Grocery_store_menu():
    print("*****GROCERY STORE MENU*****")
    print("1.Add items to their cart.\n2.Remove items.\n3.View the total price.\n4.Exit.")
total = 0
while True:
    Grocery_store_menu()
    choice = int(input("Enter the Choice:"))
    if choice == 1:
        cost = int(input("Enter items cost:"))
        total += cost
        print("Item added")
    elif choice == 2:
        cost = int(input("Enter items cost to remove:"))
        total -= cost
        print("Item removed")
    elif choice == 3:
        print("Total:",total)
    elif choice == 4:
        print("Exiting...")
        break
    else:
        print("Invalid input! Try Again...")

#4th Menu-Driven Program
def Education_System():
    print("==========EDUCATION SYSTEM==========")
    print("1.Add student details.\n2.Display student details.\n3.Exit.")
student = {}
while True:
    Education_System()
    choice = int(input("Enter your choice:"))
    if choice == 1:
        name = input("Enter student name:")
        roll_no = int(input("Enter roll number:"))
        marks = float(input("Enter marks:"))
        student["Name"]=name
        student["Roll_No."]=roll_no
        student["Marks"]=marks
        print("Added")
    elif choice == 2:
        if student:
            print("*******STUDENT DETAILS*******")
            print(f"Name:{student["Name"]}\nRoll_Number:{student["Roll_No."]}\nMarks:{student["Marks"]}")
        else:
            print("No info.")
    elif choice == 3:
        print("Ouiting...Thank you!")
    else:
        print("Invalid Choice!Try Again...")