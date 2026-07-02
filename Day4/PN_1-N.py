# Print all prime numbers from 1 to N

n = int(input("Enter the value of N: "))

print("Prime numbers from 1 to", n, "are:")

for num in range(2, n + 1):
    for i in range(2, num):
        if num % i == 0:
            break
    else:
        print(num, end=" ")