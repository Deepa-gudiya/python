# Average of list elements

numbers = list(map(int, input("Enter list elements separated by space: ").split()))

sum = 0

for num in numbers:
    sum = sum + num

average = sum / len(numbers)

print("Average =", average)