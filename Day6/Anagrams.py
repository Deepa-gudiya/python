# Check Anagram

string1 = input("Enter first string: ")
string2 = input("Enter second string: ")

if sorted(string1.lower()) == sorted(string2.lower()):
    print("The strings are Anagrams")
else:
    print("The strings are Not Anagrams")