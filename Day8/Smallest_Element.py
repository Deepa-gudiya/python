# Find the smallest element in a list

numbers = list(map(int, input("Enter list elements separated by space: ").split()))

smallest = numbers[0]

for num in numbers:
    if num < smallest:
        smallest = num

print("Smallest element =", smallest)