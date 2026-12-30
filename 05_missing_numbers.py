#finding the missing number

numbers = [1, 2, 4, 6, 7, 9]
n = 10
missing = []

for i in range(1, n + 1):
    if i not in numbers:
        missing.append(i)

print("Missing numbers:", missing)