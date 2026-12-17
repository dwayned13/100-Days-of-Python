# Exercise 1 - Positive, negative or zero
## Ask the user for a # and determine whether it is positive, negaive or zero.

num = int(input("Enter a number: "))

if num > 0:
        print("The number is positive")
elif num < 0:
        print("The number is negative")
else:
    print("The number is zero")

print()

# Exercise 2 - Even or odd
## Collect a whole # and determine whether it is even or odd. Remember the modulo operator

number = int(input("Enter a number: "))

if number % 2 == 0:
    print(f"{number} is an even number")

else:
    print(f"{number} is an odd number")


print()

# Exercise 3 - Golf score evaluation
## Ask for the user's total golf score. Display Goal achieved for scores below 90
## Almost there for scores 90-99, or Keep practicing for scores of 100 or higher

score = int(input("Enter your goal score: "))

if score < 90:
        print("Goal achieved! You broke 90")
elif score < 100:
        print("Almost there!")
else:
    print("Keep practicing!")

print()

# Exercise 4 - Shopping discount
## Collect a purchase amount. Apply a 20% discount for purchases of $100 or more, a
## 10% discount for purchases of $50-$99.99, and no discount otherwise

purchase = float(input("Enter purchase amount: $"))

if purchase >= 100:
    discount = 20
elif purchase >= 50:
    discount = 10
else:
    discount = 0

savings = purchase * (discount / 100)
finalPrice = purchase - savings

print(f"Discount: {discount}%")
print(f"Savings: $:{savings:.2f}")
print(f"Final price: ${finalPrice:.2f}")

print()

# Exercise 5 - Access control simulator
## Ask for a username and role. Grant administrator access when the username is
## admin and the role is administrator. Grant limited access when the role is employee
## otherwise, deny access

username = input("Enter username: ")
role = input("Enter role: ")

if username == "admin" and role == "administrator":
    print("Acess granted.")
elif role == "employee":
    print("Limited access granted")
else:
    print("Access denied")