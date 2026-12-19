# 2.1 - Undestanding lists
## A list allows you to store multiple values in a single variable

# Create a list containing 3 programming languages
languages = ["Python", "Java", "C"]

# Display the entire list
print(languages)

# Display the first item
print(languages[0])

print()

# 2.2 Common list operations
fruits = ["Apple", "Banana", "Orange"]

# Add an item to the end
fruits.append("Grapes")

# Remove a specific item
fruits.remove("Banana")

# Replace the first item
fruits[0] = "Strawberry"

# Display the # of items
print(len(fruits))
print(fruits)

#   --Operations--              --Purpose--
#   .append()                   Add an item
#   .remove()                   Remove an item by value
#   .pop()                      Remove an item by index
#   len()                       Count items
#   .sort()                     Sort items
#   list[0]                     Access the first item
#   list[-1]                    Access the last item
#   list[0:2]                   Retrieve the first two items

print()

# 2.3 - Combining lists and loops

scores = [95, 88, 92]

# initialize a running total
total = 0

# visit each score in the list
for score in scores:

    # add the current score to the total
    total += score

# calculate the avg. after the loop finishes
average = total / len(scores)

print(f"Average: {average:.2f}%")

print()

# 2.4 - Understanding dictionaries
## Dictionaries store information using key-value pairs

student = {"name": "Dwayne", "major": "Cybersecurity", "grade": 98}

# -Unlike a list, you retrieve dictionary valyes using their keys

# retrieve an existing value
print(student["name"])

# update an existing value
student["grade"] = 98

# add a new key-value pair
student["status"] = "Passed"

# display every key and valye
for key, value in student.items():
    print(f"{key}: {value}")


# 2.5 - List vs. dictionary

#       --List--                    --Dictionary--
#  Uses square brackets[]       Uses curly braces <escape>{} </escape>
#  Stores a sequence of items   Stores key-value pairs
#  Access using an index        Access using a key
#  Ex: assignment scores        Ex: student information