# Count consonants in a string

string = input("Enter a string: ")

count = 0

for ch in string:
    if ch.isalpha() and ch.lower() not in "aeiou":
        count = count + 1

print("Number of consonants =", count)