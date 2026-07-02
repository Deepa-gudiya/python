# Sum of even numbers in a list

numbers = list(map(int, input("Enter list elements: ").split()))

sum = 0

for num in numbers:
    if num % 2 == 0:
        sum = sum + num

print("Sum of even numbers =", sum)