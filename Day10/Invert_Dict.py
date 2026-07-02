# Invert a dictionary

dictionary = eval(input("Enter a dictionary: "))

inverted = {}

for key, value in dictionary.items():
    inverted[value] = key

print("Inverted Dictionary:")
print(inverted)