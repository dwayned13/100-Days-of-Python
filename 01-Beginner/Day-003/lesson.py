# Expanding on Arithmetic operators

## 2.1 - Understanding modulo - returns the remainder after division
### modulo is useful for identifying even and odd numbers, working with time and calculating remaining quantities

number = 17
print(number // 5)
print(number % 5)

## 2.2 - Order of operations
print(10 + 5 * 2)
print((10 + 5) * 2)

## 2.3 - Percentages
price = 100
discount_percent = 15

discount = price * (discount_percent / 100)
final_price = price - discount

print(f"Discount: ${discount:.2f}")
print(f"Final price: ${final_price:.2f}")

## 2.4 - Rounding versus formatting
number = 12.56789

print(round(number, 2))
print(f"{number:.2f}")