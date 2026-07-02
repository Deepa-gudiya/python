# Find pairs with a given sum

numbers = list(map(int, input("Enter list elements: ").split()))

target = int(input("Enter the target sum: "))

print("Pairs are:")

for i in range(len(numbers)):
    for j in range(i + 1, len(numbers)):
        if numbers[i] + numbers[j] == target:
            print(numbers[i], numbers[j])