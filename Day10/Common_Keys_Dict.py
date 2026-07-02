# Find common keys in two dictionaries

dict1 = eval(input("Enter first dictionary: "))
dict2 = eval(input("Enter second dictionary: "))

print("Common Keys:")

for key in dict1:
    if key in dict2:
        print(key)