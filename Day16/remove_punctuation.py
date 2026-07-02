# Remove punctuation from a string

string = input("Enter a string: ")

result = ""

punctuation = '''!()-[]{};:'"\,<>./?@#$%^&*_~'''

for ch in string:
    if ch not in punctuation:
        result += ch

print("String after removing punctuation:")
print(result)