# Find the missing number in a sequence

numbers = list(map(int, input("Enter the sequence (space-separated): ").split()))

n = len(numbers) + 1

expected_sum = n * (n + 1) // 2
actual_sum = sum(numbers)

missing = expected_sum - actual_sum

print("Missing number =", missing)