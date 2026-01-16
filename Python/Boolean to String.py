# Published by Mubashir Hassan

# Create a function that takes a boolean variable "flag" and returns it as string

# Examples:
# bool_to_string(True) -> "True"

flag = True

def bool_to_string(flag):
    result = ""

    if flag == True:
        result = "True"
    else:
        result = "False"
    return result

# or return str(flag)
print(bool_to_string(flag))
