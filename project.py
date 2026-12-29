
# money management system project

# expanse lazy money
expense = []  # list of my expenses

print("welcome to lazy money")

while True:
    print("======menu======")
    print("1. Add expense")
    print("2. View expenses")
    print("3. View total expense")
    print("4. Exit")

    choice = int(input("Enter your choice (1-4): "))

    # add expense
    if choice == 1:
        date = input("Enter the date: ")
        amount = float(input("Enter the expense amount: "))
        category = input("Enter the expense category (food, transport, entertainment, book): ")
        description = input("Enter a description for the expense: ")

        # dictionary to store the expense details
        expense_details = {
            'date': date,
            'amount': amount,
            'category': category,
            'description': description
        }

        expense.append(expense_details)
        print("\nExpense added successfully! Thanks for using lazy money")

    # 2 view expense
    elif choice == 2:
        if len(expense) == 0:
            print("No expenses recorded yet.")
        else:
            print("===============Expense List===============")
            count = 1
            for exp in expense:
                print(f"{count}: Date: {exp['date']}, Amount: {exp['amount']}, Category: {exp['category']}, Description: {exp['description']}")
                count += 1

    # 3 view total expense
    elif choice == 3:
        total = 0
        for exp in expense:
            total = total + exp['amount']
        print(f"\nTotal expense: {total}")

    # 4 exit
    elif choice == 4:
        print("Thank you for using lazy money. Goodbye!")
        break

    else:
        print("Invalid choice. Please try again.")

