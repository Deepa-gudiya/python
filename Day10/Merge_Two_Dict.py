# Merge two dictionaries

dict1 = eval(input("Enter first dictionary: "))
dict2 = eval(input("Enter second dictionary: "))

merged = dict1.copy()
merged.update(dict2)

print("Merged Dictionary =", merged)