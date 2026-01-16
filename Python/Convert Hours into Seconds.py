# Published by vibranium777

# Write a function that converts hours into seconds

# Examples
# how_many_seconds(2) -> 7200
# how_many_seconds(10) -> 36000

hour = 10

# 60 seconds is 1 min
# 60 min is 1 hour
def how_many_seconds(x):
    return (x * 60 * 60)

print(how_many_seconds(hour))
