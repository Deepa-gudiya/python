# Count occurrences of each character

string = input("Enter a string: ")

count = {}

for ch in string:
    if ch in count:
        count[ch] += 1
    else:
        count[ch] = 1

print("Character Frequencies:")

for key, value in count.items():
    print(key, ":", value)