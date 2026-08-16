total = 0

while True:
    expense = input("Enter Expense (or type 'quit' to finish): ")

    if expense.lower() == "quit":
        break

    try:
        expense = int(expense)
        total += expense
    except ValueError:
        print("Invalid Input! Please enter a number.")

print("\n------ Expense Summary ------")
print("Total Spent =", total)