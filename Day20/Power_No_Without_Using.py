# Power of a number without using **

base = int(input("Enter base: "))
power = int(input("Enter exponent: "))

result = 1

for i in range(power):
    result = result * base

print("Result =", result)