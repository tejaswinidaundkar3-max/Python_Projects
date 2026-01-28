# expense tracker project

expensesList = [] #list of expenses in the form of dictionary

while True:
    print("---MENU---")
    print("1.Add Expenses")
    print("2.View all expenses")
    print("3.View total amount of expenses") 
    print("4.Exit")

    choice = int(input("Enter your choice:"))

#Add Expenses
    if(choice == 1):
        date = (input("Enter the date:"))
        category = input("Enter the category(shopping,movie,food,travel,books,etc.):")
        description = input("Enter short line about your expense:")
        amount = float(input("Enter the amount of expense:"))

        expense= {
            "date": date,
            "category": category,
            "description": description,
            "amount": amount
        }

        expensesList.append(expense)
        print("\n Expense is added successfully")

#VIEW ALL EXPENSES
    elif(choice == 2):
        if(len(expensesList)==0):
            print("No expenses added.")
        else:
            print("==== Total Expenses are ====")
            count= 1
            for eachexpense in expensesList:
                print(f"{count} -> {eachexpense["date"]}, {eachexpense["category"]}, {eachexpense["description"]}, {eachexpense["amount"]}")
                count = count+1

#VIEW TOTAL AMOUNT OF EXPENSES
    elif(choice == 3):
        total= 0
        for eachexpense in expensesList:
            total = total + eachexpense["amount"]

        print("\n TOTAL AMOUNT OF EXPENSES =", total)

#EXIT
    elif(choice == 4):
        print("Thanks for using our system.")
        break

    else:
        print("INVALID CHOICE. TRY AGAIN")