# Find second largest element
# With sort()

numbers = [12, 45, 67, 89, 34]

numbers.sort()

print("Second Largest:", numbers[-2])

# Without sort()
numbers = [12, 45, 67, 89, 34]

largest = second = numbers[0]

for num in numbers:
    if num > largest:
        second = largest
        largest = num
    elif num > second and num != largest:
        second = num

print("Second Largest:", second)