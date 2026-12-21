numbers = []

for i in range(5):
	n = int(input("Number likho: "))
	numbers.append(n)

total = sum(numbers)
average = total / len(numbers)

print("Total:", total)
print("Average:", average)
print("Biggest:", max(numbers))
print("Smallest:", min(numbers))

if numbers[-1] > numbers[0]:
	print("Trend: Up")
elif numbers[-1] < numbers[0]:
	print("Trend: Down")
else:
	print("Trend: Same")
