## Project 7 - ATM SIMULATOR
## Build an interactive ATM simulator that allows a customer to:
# - Check their balance
# - Deposit money
# - Withdraw money
# - Exit the ATM
## Stat with an account balance of $1,000.00

print("=" * 40)
print(" ATM SIMULATOR".center(40))
print("=" * 40)
print()

# Starting balance
balance = 1000.00

# Create a functon to disply the ATM menu
def display_menu():
    print("1. Check balance")
    print("2. Deposit money")
    print("3. Withdraw money")
    print("4. Exit")

# Display the customer's current balance
def check_balance(balance):
    print(f"Current balance: ${balance:,.2f}")

# Create a function to deposit money
def deposit(balance):

    # Ask the customer for a despoit amount
    amount = float(input("Enter deposit amount: $"))

    # Check if the deposit amount is valid
    if amount > 0:
        balance += amount
        print("Deposit successful.")
    else:
        print("Invalid deposit amount.")

    # Reutnr the updated balance
    return balance

# Create a function to withdraw money
def withdraw(balance):

    # Ask the customer for a withdrawl amount
    amount = float(input("Enter withdrawl amount: $"))

    # Check for an invalid amount
    if amount <= 0:
        print("Invalid withdrawl amount.")

    # Check if the customer has enough funds
    elif amount > balance:
        print("Insufficient funds.")

    # Subtract the withdrawl from the balance
    else:
        balance -= amount
        print("Withdrawl successful.")

    # Return the updated balance
    return balance

# Keep the ATM running until the customer exits
while True:

    # Display the ATM menu
    display_menu()

    # Ask the customer to select an option
    choice = input("Select an option: ")

    if choice == "1":
        check_balance(balance)

    elif choice == "2":
        balance = deposit(balance)

    elif choice == "3":
        balance = withdraw(balance)

    elif choice == "4":
        print("Thank you for using the ATM.")
        break

    else:
        print("Invalid option. Try again.")

    print()