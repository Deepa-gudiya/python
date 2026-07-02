# Generate all combinations

from itertools import combinations

string = input("Enter a string: ")

print("Combinations:")

for i in range(1, len(string) + 1):
    comb = combinations(string, i)

    for c in comb:
        print("".join(c))