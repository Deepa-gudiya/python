# Check balanced brackets

expression = input("Enter an expression: ")

stack = []

balanced = True

for ch in expression:
    if ch == "(":
        stack.append(ch)
    elif ch == ")":
        if stack:
            stack.pop()
        else:
            balanced = False
            break

if balanced and len(stack) == 0:
    print("Brackets are Balanced")
else:
    print("Brackets are Not Balanced")