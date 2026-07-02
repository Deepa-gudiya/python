# Count occurrence of each digit

number = input("Enter a number: ")

count = {}

for digit in number:
    if digit in count:
        count[digit] += 1
    else:
        count[digit] = 1

print("Digit Occurrences:")

for key, value in count.items():
    print(key, ":", value)