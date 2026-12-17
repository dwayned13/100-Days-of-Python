# Project 004
## build a program that calculates a student's avg. grade, assigns a letter grade
## and determines whether the sudent passed.

print("=" * 40)
print("STUDENT GRADE CALCULATOR".center(40))
print("=" * 40)

# Prompt user's to input name
name = input("Enter your student's name: ")

# Prompt user to enter grades for 3 assignments
assign1 = int(input("Assignment 1: "))
assign2 = int(input("Assignment 2: "))
assign3 = int(input("Assignment 3: "))

# The average of the 3 assignments
average = (assign1 + assign2 + assign3) / 3

# Determine grade
if average >= 90:
    grade = "A"
elif average >= 80:
    grade = "B"
elif average >= 70:
    grade = "C"
elif average >= 60:
    grade = "D"
else:
    grade = "F"

# Determine passing status
if average >= 70:
    status = "Passed"
else:
    status = "Failed"

print()
print(" GRADE REPORT ".center(40, "-"))
print(f"Student: {name}")
print(f"Average: {average:.2f}%")
print(f"Letter grade: {grade}")
print(f"Status: {status}")
print("=" * 40)