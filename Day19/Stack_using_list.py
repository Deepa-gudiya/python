# Stack using list

stack = []

n = int(input("Enter number of elements: "))

for i in range(n):
    element = input("Enter element: ")
    stack.append(element)

print("Stack =", stack)

print("Popped Element =", stack.pop())

print("Stack after pop =", stack)