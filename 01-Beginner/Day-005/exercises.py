# Exercise 1 - Number counter
## Use a for loop to display numbers 1 through 10

for i in range(1, 11):
    print(i)

print()

# Exercises 2 - Multiplication table
## Ask the user for a nummber and display its multiplication table from 1 through 10.

# Ask the user for a whole number
number = int(input("Enter a number: "))

# Repeat the loop using numbers 1 though 10
for i in range(1, 11):

    # Multiply the user's number by the current loop #
    result = number * i

    # Display the * equation and it's result
    print(f"{number} x {i} = {result}")

print()

# Exercise 3 - Even and odd counter
## Loop through numbers 1-20. Use modulo and conditional statements to count how
## many numbers are even and odd
    
# Initialize both counters to 0
evenCount = 0
oddCount = 0

# Loop through # 1 - 20
for i in range(1, 21):

     # Check if the # is divisible by 2
    if i % 2 == 0:
        # Increase the even counter by 1
        evenCount += 1

    # Otherwise, the # is odd
    else:
        # Increase the odd counter by 1
        oddCount += 1

# Display the final totals
print(f"Total even numbers: {evenCount}")
print(f"Total odd numbers: {oddCount}")

print()

# Exercises 4 Assignment average calculator
## Ask how many assignments the student completed. Use a loop to collect each score,
## calculate the total, and dislay the average

# Ask the user how many assignments they completed
assign = int(input("Nunber of assignments: "))

# initialize the total score to 0
total = 0

# Loop through each assignment
for i in range(1, assign + 1):

    #Collect the current assignment score
    score = float(input(f"Assignment {i}: "))

    # Add the score to the running total
    total += score

# Calculate the average
average = total / assign

# Display the avg. to two decimal places
print(f"Average: {average:.2f}%")

print()

# Exercise 5 - Login attempt simulator
## Give the user three attempts to enter the correct practiuce password,
## Python123. Stop the loop if the password is correct. Otherwise, display
## Account locked after three failed attempts.

# Store the correct practice password
correctPassword = "Python123"

# max # of login attempts
maxAttempts = 3

# Give the user 3 attempts to log in
for i in range(1, maxAttempts + 1):

    # Ask the user to enter their password
    password = input("Enter password: ")

    # Check if the password is correct
    if password == correctPassword:
        print("Access granted.")

        # Stop the loop immediately
        break

    else:
        # Calculate the remaining attempts
        remaining = maxAttempts - i

        # Check if attempts are still available
        if remaining > 0:
            print(f"Incorrect. {remaining} attempts remaining.")

        # Lock the account if no attempts remain
        else:
            print("Account locked.")