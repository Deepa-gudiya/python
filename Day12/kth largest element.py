# Find kth largest element

numbers = list(map(int, input("Enter list elements: ").split()))

k = int(input("Enter the value of k: "))

numbers.sort(reverse=True)

print(k, "th largest element =", numbers[k - 1])