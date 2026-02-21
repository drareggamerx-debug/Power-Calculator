#Power Calulator Loops write a program to calculate the n number power  of a given number?
base = float(input("Enter the base number: "))
exponent = int(input("Enter the exponent: "))
result = 1
for i in range(exponent):
    result *= base
    print(f"{base} raised to the power of {exponent} is: {result}")