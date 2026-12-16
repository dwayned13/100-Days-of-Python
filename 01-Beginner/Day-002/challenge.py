# Build a calculator that accepts two numbers from a user 
# and automatically performs four arithmetic operations

print("===========================")
print("Python Calculator")
print("===========================")

# Prompt user to enter first numer
num1 = int(input("Enter first number: "))

# Promput user to enter second number
num2 = int(input("Enter second number: "))

# Addition
Add = num1 + num2
#Subtraction
Sub = num1 - num2
# Multiplication
Mul = num1 * num2
# Division
Div = num1 / num2

print()

print("---Results---")
print(f"Addition: {Add}")
print(f"Subtraction: {Sub}")
print(f"Multiplication: {Mul}")
print(f"Division: {Div}")
print("===========================")