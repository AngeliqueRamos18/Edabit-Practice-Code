# Published by Helen Yu

# Write a function that takes the base and height of a triangle and return its area

# Examples
# tri_area(3, 2) -> 3
# tri_area(7, 4) -> 14
# tri_area(10, 10) -> 50

# Notes
# Area of triangle = (Base * height) / 2

base = 7
height = 4

def tri_area(base, height):
    return (base * height) / 2

print(tri_area(base, height))