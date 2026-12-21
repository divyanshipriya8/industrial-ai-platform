numbers = []

n = int(input("Kitne number? "))

for i in range(n):
	num = int(input("Number likho: "))
	numbers.append(num)

print(numbers)

biggest = 0
start = 0

end = 0

for i in range(1, n):
	diff = abs(numbers[i] - numbers[i - 1])
	if diff > biggest:
		biggest = diff
		start = numbers[i - 1]
		end = numbers[i]

print(start, "se", end, "tak, jump", biggest)
