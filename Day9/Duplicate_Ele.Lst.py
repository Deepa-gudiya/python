# Find duplicate elements in a list

numbers = list(map(int, input("Enter list elements: ").split()))

duplicates = []

for num in numbers:
    if numbers.count(num) > 1 and num not in duplicates:
        duplicates.append(num)

print("Duplicate elements =", duplicates)