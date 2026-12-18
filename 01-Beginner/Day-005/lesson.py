# 2.1 - For loops
## A for loop allows you to iterate over a sequence of values

for i in range(5):
    print(i)

# -Code-                  -Purpose-
#  for                   Begins the loop
#  i                     variable holding the current value
#  in                    Connects the variable to the seqquence
#  range(5)              Generates inegers from 0 through 4
#  :                     Begins the loop body

# 2.2 - Understanding (range)
## range(start, stop, step)

# --Example--                   Values generated
# range(5)                          0,1,2,3,4
# range(1, 6)                       1,2,3,4,5
# range(2, 11,2)                    2,4,6,8,10
# range(5, 0, -1)                   5,4,3,2,1

print()

# 2.3 - While loops
## A while loop repeats as long as a condition remains true.

count = 1

while count <= 5:
    print(count)
    count += 1

# **if you forget to increment count, the loop will continue indefinitely (infinite loop)

print()

# 2.4 - Accumulators
## accumulators allow you to keep a running total.

total = 0

for number in range(1, 6):
    total += number
print(total)

## This concept is useful for calculating totals, averages, counting events, and analyzing data

print()

# 2.5 - Break and continue
## break stops the entire loop

for number in range(1, 10):
    if number == 5:
        break
    print(number)

print()

## continue skps the current iteration and moves to the next one.

for number in range(1, 6):
    if number == 3:
        continue
    print(number)


## ----Feature----              ---When to use it---
#       for                       Iterate over a sequence
#       while                     Repeat until a condition changes
#       break                     Stop the loop early
#       continue                  Skip an iteration