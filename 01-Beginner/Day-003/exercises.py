# Excercise 1 - Rectangle calculator
## Collect the length and width of a rectangle. Calculate area and perimeter

num1 = int(input("Enter length: "))
num2 = int(input("Enter width: "))

area = num1 * num2
print(f"Area is {area}")
length = num1 + num1 + num2 + num2
print(f"Length is {length}")

print()

# Exercise 2 - Discount calculator
## Collect an item's original price and discount %. Calculate the discount amount and final price

price = float(input("Enter price: $"))
discountPerc = 25

discount = price * (discountPerc / 100)
finalPrice = price - discount

print(f"You saved: ${discount:.2f}")
print(f" Final price: ${finalPrice:.2f}")

print()

# Exercise 3 - Time converter
## Ask the user for a total number of mins. Convert the # into hours and remaining mins

totalMins = int(input("Enter total minutes: "))

hours = totalMins // 60
mins = totalMins % 60
print(f"{hours} hours and {mins} minutes")

print()

# Exercise 4 - Golf score calculator
## Collect the user's total golf strokes and course par. Cal the diff and avg strokes per hole for an 18-hole round

strokes = int(input("Enter total strokes: "))
par = int(input("Enter course par: " ))

diff = strokes - par
avg = strokes / 18

print(f"Score relative to par: {diff}")
print(f"Average strokes per hole: {avg:.2f}")

print()

# Exercise 5 - File storage calculator
## Collect a file size in bytes. Convert it to KiB and MiB using 1024 bytes per KiB and 1024 KiB per MiB

fileSize = int(input("Enter file size in bytes: "))

kib = fileSize / 1024
mib = kib / 1024

print(f"File size: {kib} KiB")
print(f"File size: {mib} MiB")