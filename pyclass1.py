import math

operation = input("""
addition
subtraction
multiplication
division
exponent
square root
percentage
factorial
logarithm
natural logorithm
sin
cos
tan
constants
What operation do you wish to use?: 
""")

a = float(input("Number a: "))
b = float(input("number b: "))

if operation == "addition":
    print(a + b)
elif operation == "subtraction":
    print(a - b)
elif operation == "multiplication":
    print(a * b)
elif operation == "division":
    print(a / b)
elif operation == "exponent":
    print(a ** b)
elif operation == "square root":
    print(math.sqrt(a))
elif operation == "percentage":
    print(a *(b / 100))
elif operation == "factorial":
    print(math.factorial(int(a)))
elif operation == "logarithm":
    print(math.log10(a))
elif operation == "natural logorithm":
    print(math.log(a))
elif operation == "sin":
    print(math.sin(math.radians(a)))
elif operation == "cos":
    print(math.cos(math.radians(a)))
elif operation == "tan":
    print(math.tan(math.radians(a)))
elif operation == "constants":
    constant = input("Which constant do you want (pi/e): ")
    if constant == "pi":
        print(math.pi)
    elif constant == "e":
        print(math.e)
else:
    print("operation not found")
