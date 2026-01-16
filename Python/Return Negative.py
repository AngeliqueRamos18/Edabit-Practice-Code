# Return the parameter as negative

# Examples
# return_negative(3) -> -3
# return_negative(-4) -> -4

num = -4

def return_negative(n):
    if n < 0:
        return n
    return -n

print(return_negative(num))