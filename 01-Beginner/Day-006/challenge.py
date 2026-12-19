## Project 006 - Shopping Car Simulator
### Build a program that allows a customer to select prodcuts, add them to a shopping cart
### and calculate their total purchase.

# a dictionary of products and their prices
products = {"Milk": 3.50,
         "Bread": 2.50,
         "Eggs": 4.00,
         "Chicken": 8.00}

# create an empty shopping cart
cart = []

# initialize the total purchase cost
total = 0

# display for the heading
print("=" * 40)
print("SHOPPING CART SIMULATOR".center(40))
print("=" * 40)

# display available products and their prices
for product, price in products.items():
    print(f"{product}: ${price:.2f}")

print()

# continue asking for products until the user enters done
while True:
    item = input("Enter item: ").strip().title()

    # exit the loop when the customer enters done
    if item == "Done":
        break

    # add valid products to the cart
    elif item in products:
        cart.append(item)
        print(f"{item} added to cart.")

    # handle invalid products
    else:
        print("Product not available. Try again")

print()
print("RECEIPT ".center(40, "-"))

# calculate the total and display selected products
for item in cart:
    price = products[item]
    total += price
    print(f"{item}: ${price:.2f}")

# display the purchase summary
print()
print(f"Total items: {len(cart)}")
print(f"Total cost: ${total:.2f}")
print("=" * 40)