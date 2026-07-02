# Count frequency of each element

numbers = [1, 2, 3, 2, 4, 1, 5, 2]

frequency = {}

for num in numbers:
    if num in frequency:
        frequency[num] += 1
    else:
        frequency[num] = 1

print("Element Frequencies:")
for key, value in frequency.items():
    print(key, ":", value)