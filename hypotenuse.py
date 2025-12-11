import math
import typing as t

def calc_hypotenuse(a: float , b: float) -> float:
    return math.sqrt(a**2 + b**2)

a = float(input("The first side: "))
b = float(input("The second side: "))

hypotinuos = calc_hypotenuse(a,b)

print(f"Hypotinous: {hypotinuos}")
