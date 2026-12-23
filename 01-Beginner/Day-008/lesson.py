## Quick refresher - Functions
### understanding the difference between defining, calling, and returning from a function

# Define a function with two parameters
def calculate_total(price, quantity):

    # Calculate the total
    total = price * quantity

    # Return the calculated value
    return total

# Call the function with two arguments
result = calculate_total(5, 3)

# Display the returned value
print(result)


## Arguments (5,3) ---> Function (5 * 3) ---> Return value (15)

### Remember:
    # def creates the function
    # Parameters receive information
    # return sends information back
    # Calling the function executes its instructions