# Sum of all elements in a list

numbers = list(map(int, input("Enter list elements separated by space: ").split()))

sum = 0

for num in numbers:
    sum = sum + num

print("Sum of elements =", sum)