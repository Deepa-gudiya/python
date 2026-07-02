# Split a list into equal parts

numbers = list(map(int, input("Enter list elements: ").split()))

parts = int(input("Enter number of equal parts: "))

size = len(numbers) // parts

for i in range(0, len(numbers), size):
    print(numbers[i:i + size])