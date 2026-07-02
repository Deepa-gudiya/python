# Binary Search

numbers = list(map(int, input("Enter sorted list elements: ").split()))

key = int(input("Enter the element to search: "))

low = 0
high = len(numbers) - 1

found = False

while low <= high:
    mid = (low + high) // 2

    if numbers[mid] == key:
        print("Element found at index", mid)
        found = True
        break
    elif numbers[mid] < key:
        low = mid + 1
    else:
        high = mid - 1

if not found:
    print("Element not found")