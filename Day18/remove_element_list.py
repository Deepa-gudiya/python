# Remove a specific element from a list

numbers = list(map(int, input("Enter list elements: ").split()))

element = int(input("Enter the element to remove: "))

if element in numbers:
    numbers.remove(element)
    print("Updated List =", numbers)
else:
    print("Element not found in the list.")