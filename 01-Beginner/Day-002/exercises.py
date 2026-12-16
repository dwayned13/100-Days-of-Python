# Exercise 1 - Personal Info.

name = input("Enter your name: ")
age  = int(input("Enter your age: " ))
goal = input("Enter your career goal: ")

print()

print(f"{name} is {age} years old")
print(f"Career goal: {goal}")

print()

# Exercises 2 - Age calculator
## Ask user's current age and calulate their agine in 10 years

age = int(input("Enter your age: " ))
print(f"In 10 years, you will be {age + 10}")

print()

# Exercise 3: Multiplication calculator
a = int(input("Enter first number: "))
b = int(input("Enter second number: "))
print(f"Results of {a} * {b} = {a * b}")

print()

# Exercise 4 - Weekly paycheck calculator
hourly = float(input("Enter hourly rate: "))
hoursWorked = float(input("Enter hours worked: "))

Gross = hourly * hoursWorked
print(f"Gross pay: ${Gross:.2f}")

print()

# Exercises 5 - Temperature converter
## Collect a fahrenheit temperature and convert it to Celsius
fahr = float(input("Enter Fahrenheit: "))
cels = (fahr - 32) * 5 / 9
print(f"Celsius is: {cels:.1f}")