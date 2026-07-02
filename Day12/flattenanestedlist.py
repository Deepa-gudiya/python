# Flatten a nested list

nested_list = eval(input("Enter a nested list: "))

flat_list = []

for sublist in nested_list:
    for item in sublist:
        flat_list.append(item)

print("Flattened List =", flat_list)