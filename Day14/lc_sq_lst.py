# Find the longest consecutive sequence

numbers = list(map(int, input("Enter list elements: ").split()))

numbers = sorted(set(numbers))

longest = 1
current = 1

for i in range(1, len(numbers)):
    if numbers[i] == numbers[i - 1] + 1:
        current += 1
        if current > longest:
            longest = current
    else:
        current = 1

print("Length of longest consecutive sequence =", longest)