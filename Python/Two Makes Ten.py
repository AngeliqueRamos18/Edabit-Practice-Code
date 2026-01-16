# Published by serf

# Create a function that takes two arguments. Both arguments are integers, 
# a and b. Return True if one of them is 10 or if their sum is 10.

# Examples
# makes10(9, 10) ➞ True
# makes10(9, 9) ➞ False
# makes10(1, 9) ➞ True

a = 1
b = 9

def makes10(a, b):
    if a == 10 or b == 10:
        return True 
    elif (a + b) == 10:
        return True
    
    return False


print(makes10(a, b))


# Preferred Solution ===================

def preferred(a,b):
    return 10 in [a, b, a+b]

print("Preferred: ", preferred(a,b))