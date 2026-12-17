# 2.1 Comparsion operators
## Comparison operators evaluate a condition and return either Trust or False

#Operator            Meaning             Example         Result
#==                  Equal to            10 == 10        True
#!=                  Not equal to        10 != 5         True
#>                   Greater than        10 > 5          True
#<                   Less than           10 < 5          False
#>=                 Greater or equal to  10 >= 10        True
#<=                  Less or equal to    5 <= 10         True

# 2.2 If statements
## An if statement executes code only when a condition is true

age = int(input("Enter your age: "))

if age >= 18:
        print("You are an adult.")

# 2.3 If and else
age = int(input("Enter your age: "))

if age >= 18:
        print("You are an adult.")
else:
    print("You are a minor.")


# 2.4 If, elif and else
## use elif when there are multiple possible conditions
temperature = float(input("Enter temperature: "))

if temperature >= 90:
        print("Hot")
elif temperature >= 70:
        print("Warm")
elif temperature >= 50:
        print("Cool")
else:
        print("Cold")


# 2.5 Logical operators
## Logical operators allow you to combine multiple conditions

#   Operators                      Purpose
#     and                         both conditions must be true
#     or                          at least one condition must be true
#.    not                         reverses a Boolean value

# Example
print()

username = input("Enter username: ")
password = input("Enter password: ")

if username == "admin" and password == "Python123":
        print("Access granted.")
else:
        print("Access denied.")
