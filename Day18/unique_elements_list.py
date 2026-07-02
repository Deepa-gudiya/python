# Find unique elements in a list

numbers = list(map(int, input("Enter list elements: ").split()))

unique = []

for num in numbers:
    if numbers.count(num) == 1:
        unique.append(num)

print("Unique Elements =", unique)