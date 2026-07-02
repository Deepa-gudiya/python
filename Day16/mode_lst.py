# Find the mode of a list

numbers = list(map(int, input("Enter list elements: ").split()))

mode = numbers[0]
max_count = numbers.count(mode)

for num in numbers:
    if numbers.count(num) > max_count:
        max_count = numbers.count(num)
        mode = num

print("Mode =", mode)