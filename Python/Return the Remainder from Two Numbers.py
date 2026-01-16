# There is a single operator in Python, capable of providing the remainder
# of a division operation. Two numbers are passed as parameters. The first parameter
# divided by the second parameter will have a remainder, possibly zero. Return that value

# Examples
# remainder(1, 3) -> 1
# remainder(3, 4) -> 3   
# remainder(5, 5) -> 0

# Notes ======
# The tests only use positive integers
# Don't forget the return the result


# Whenever you divide two numbers, you will take the remainder of it
# If the second parameter is larger than the first, the result is simply the first parameter
x = 3
y = 4

def remainder(x, y):
    return x % y

print(remainder(x, y))