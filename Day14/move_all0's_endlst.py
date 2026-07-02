# Move all zeros to the end

numbers = list(map(int, input("Enter list elements: ").split()))

result = []

for num in numbers:
    if num != 0:
        result.append(num)

zero_count = numbers.count(0)

for i in range(zero_count):
    result.append(0)

print("Updated List =", result)