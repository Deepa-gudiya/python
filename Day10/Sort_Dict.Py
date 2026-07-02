# Sort dictionary by values

dictionary = eval(input("Enter a dictionary: "))

sorted_dict = dict(sorted(dictionary.items(), key=lambda item: item[1]))

print("Dictionary sorted by values:")
print(sorted_dict)