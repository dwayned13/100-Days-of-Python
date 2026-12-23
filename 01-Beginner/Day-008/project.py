### Project 08 - Expense Tracker
## Build an expense tracker that allows the user to: 
    # - Add an expense
    # - View all expenses
    # - Calculate total spending
    # - Exit the program

print("=" * 40)
print("EXPENSE TRACKER".center(40))
print("=" * 40)
print()

# Create an empty list to store expenses
expenseList = []

# Define a function to display the menu options
def display_menu():
    print("1. Add expense")
    print("2. View expenses")
    print("3. Total expenses")
    print("4. Exit")
    print()

# Functtion - add an expense
def add_expense(expenseList):

    # Collect expense information
    name = input("Enter expense name: ")
    amount = float(input("Enter expense amount: $"))
    
    # Make sure the amount is greater than zero)
    if amount <= 0:
        print("Invalid amount.")
        return

    # Create a dictionary to store the expense
    expense = { "name": name, "amount": amount }

    # Add the dictionary to the expense list
    expenseList.append(expense)

    print("Expense added successfully!")

# Function - View all expenses
def view_expenses(expenseList):

    # Check whether the list is empty
    if len(expenseList) == 0:
        print("No expenses recorded.")
        return

    # Display the expenses header
    print()
    print(" EXPENSES ".center(40, "-"))

    # Start numbering the expenses
    count = 1

    # Loop through every expense in the list
    for expense in expenseList:

        # Retrieve values using dictionary keys
        name = expense["name"]
        amount = expense["amount"]

        # Display the expense
        print(f"{count}. {name} - ${amount:.2f}")

        # Increase the counter
        count += 1

# Function - Calculate total expenses
def total_expenses(expenseList):
    # Check whether the list is empty
    if len(expenseList) == 0:
        print("No expenses recorded.")
        return

    # Initialize a variable to hold the total
    total = 0

    # Loop through every expense in the list
    for expense in expenseList:

        # Retrieve the amount using dictionary keys
        amount = expense["amount"]

        # Add the amount to the total
        total += amount

    # Display the total expenses
    print(f"Total expenses: ${total:.2f}")

# Main program
# Repeat until the user chooses to exit
while True:
    # Display the menu options
    display_menu()

    # Get the user's choice
    choice = input("Enter your choice (1-4): ")

    # Perform the corresponding action based on the user's choice
    if choice == "1":
        add_expense(expenseList)
    elif choice == "2":
        view_expenses(expenseList)
    elif choice == "3":
        total_expenses(expenseList)
    elif choice == "4":
        print("Exiting the program. Goodbye!")
        break
    else:
        print("Invalid choice. Please try again.")

    print()

    