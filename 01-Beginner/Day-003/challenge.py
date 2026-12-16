## Create a program that calculates a restuarant bill, adds a tip and splits
## the total among multiple people

print("=========================================")
print("RESTAURANT BILL CALCULATOR")
print("=========================================")

bill = float(input("Enter total bill: $"))
tip = float(input("Enter tip percentage: "))
numPeople = int(input("Number of people: "))

subTotal = bill
tipAmount = bill * (tip / 100)
totalBill = bill + tipAmount
amountPerPerson = totalBill / numPeople

print()
print("-------BILL SUMMARY-------")
print(f"Subtotal: ${subTotal:.2f}")
print(f"Tip amount: ${tipAmount:.2f}")
print(f"Total bill: ${totalBill:.2f}")
print(f"Amount/person: ${amountPerPerson:.2f}")