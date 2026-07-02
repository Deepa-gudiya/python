# Remove duplicates from a list

numbers = [1, 2, 2, 3, 4, 4, 5, 1]

unique = []

for num in numbers:
    if num not in unique:
        unique.append(num)

print("List after removing duplicates:", unique)