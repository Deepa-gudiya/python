# Queue using list

queue = []

n = int(input("Enter number of elements: "))

for i in range(n):
    element = input("Enter element: ")
    queue.append(element)

print("Queue =", queue)

print("Deleted Element =", queue.pop(0))

print("Queue after deletion =", queue)