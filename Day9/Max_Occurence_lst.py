# Find the maximum occurring element

numbers = list(map(int, input("Enter list elements: ").split()))

max_element = numbers[0]
max_count = numbers.count(max_element)

for num in numbers:
    if numbers.count(num) > max_count:
        max_count = numbers.count(num)
        max_element = num

print("Maximum occurring element =", max_element)
print("Occurrences =", max_count)