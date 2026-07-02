# Generate all permutations

from itertools import permutations

string = input("Enter a string: ")

perm = permutations(string)

print("Permutations:")

for p in perm:
    print("".join(p))