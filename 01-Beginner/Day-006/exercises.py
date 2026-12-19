# Exercise 1 - Favorite programming languages
### Create a list of three programming languages. Add another language using
### append(), then use a for loop to display each language.

# list of 3 languages
language = ["Python", "Java", "C"]

# append to add another language
language.append("JavaScript")

# loop through each language and display in a list
for language in language:
    print(language)

print()

# Exercise 2 - Highest and lowest scores
### Create a list of 5 assignment scores. Display the highest score, lowest
### score and average. Practice calculating the total using a loop

# list of 5 assignment scores
scores = [98, 93, 90, 89, 87]

total = 0

# loop through each score in the list
for score in scores:
    total += score

# find the highest score in the list
highest = max(scores)

# find the lowest score in the list
lowest = min(scores)

# divide the total by the # of scores
average = total / len(scores)

# display the results
print(f"Highest score: {highest}")
print(f"Lowest score: {lowest}")
print(f"Average: {average:.2f}%")

print()

# Exercise 3 - Build a grocery list
### Create an empty list. Ask the user to enter three grocery items using
### a for loop. Add each item to the list and display the completed list.

# create an empty grocery list
groceryItems = []

# repeat three times to collect grocery items
for i in range(1, 4):
    item = input(f"Enter item {i}: ")

    # add the entered item to the list
    groceryItems.append(item)

# display the grocery list
print()
print("GROCERY LIST")

# display each item individually
for item in groceryItems:
    print(item)


print()

# Exercise 4 - Student information
### Create a dictionary containing a student's name, age, major and GPA.
### Use a loop and .items() to display every key and value.

# a dictionary containing student info.
student = {"Name": "Dwayne", "Age": 32, "Major": "Cybersecurity", "GPA": 4.0}

# display every key and value
for key, value in student.items():
    print(f"{key}: {value}")

print()

# Exercise 5 - Security event counter
### Create a lost containing Login Success, Login Failed, Login Failed, Login Success, Login Failed
### Use a loop and conditional statements to count the sucessful and failed logins

# create a list containing security events
events = ["Login Success",
          "Login Failed",
          "Login Failed",
          "Login Success",
          "Login Failed"]

# initialize counters
successful = 0
failed = 0

# examine each security event
for event in events:

    # count successful logins
    if event == "Login Success":
        successful += 1

    # count failed logins
    elif event == "Login Failed":
        failed += 1

# display the security event report
print("SECURITY EVENT REPORT")
print(f"Total events: {len(events)}")
print(f"Successful logins: {successful}")
print(f"Failed logins: {failed}")