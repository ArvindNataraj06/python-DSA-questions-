#Find the Second Largest Number 

numbers = [10, 25, 15, 40, 30]

unique_numbers = list(set(numbers))

if len(unique_numbers) >= 2:
    unique_numbers.remove(max(unique_numbers))
    print("Second largest number:", max(unique_numbers))
else:
    print("No second largest number")