# Count occurrences of words in a paragraph

paragraph = input("Enter a paragraph: ")

words = paragraph.lower().split()

count = {}

for word in words:
    if word in count:
        count[word] += 1
    else:
        count[word] = 1

print("Word Occurrences:")

for key, value in count.items():
    print(key, ":", value)