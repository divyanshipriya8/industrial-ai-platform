numbers = [10, 30, 25, 40]

total = 0
count = 0

for i in range(len(numbers) - 1):
    jump = abs(numbers[i+1] - numbers[i])
    total = total + jump
    count = count + 1

average = total / count
print("Total jump:", total)
print("Kitne jump:", count)
print("Average jump:", average)