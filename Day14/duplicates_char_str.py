# Find duplicate characters in a string

string = input("Enter a string: ")

duplicates = []

for ch in string:
    if string.count(ch) > 1 and ch not in duplicates:
        duplicates.append(ch)

print("Duplicate characters:", duplicates)