# Rotate a list by N positions

numbers = list(map(int, input("Enter list elements: ").split()))

n = int(input("Enter number of positions to rotate: "))

n = n % len(numbers)

rotated = numbers[n:] + numbers[:n]

print("Rotated List =", rotated)