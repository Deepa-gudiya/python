# Find the largest word in a paragraph

paragraph = input("Enter a paragraph: ")

words = paragraph.split()

largest = words[0]

for word in words:
    if len(word) > len(largest):
        largest = word

print("Largest word =", largest)