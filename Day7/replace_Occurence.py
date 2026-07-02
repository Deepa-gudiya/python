# Replace all occurrences of a character

string = input("Enter a string: ")
old = input("Enter the character to replace: ")
new = input("Enter the new character: ")

result = string.replace(old, new)

print("Updated String:", result)