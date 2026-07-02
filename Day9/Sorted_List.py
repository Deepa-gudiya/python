# Check whether a list is sorted

numbers = list(map(int, input("Enter list elements: ").split()))

if numbers == sorted(numbers):
    print("The list is sorted.")
else:
    print("The list is not sorted.")