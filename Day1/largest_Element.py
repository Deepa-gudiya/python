# Find the largest element in a list

numbers = [12, 45, 7, 89, 34]

largest = numbers[0]

for num in numbers:
    if num > largest:
        largest = num

print("Largest element is:", largest)