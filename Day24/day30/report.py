numbers = [10, 30, 25, 40, 35]

total = 0
up = 0
down = 0

for i in range(len(numbers) - 1):
    jump = abs(numbers[i+1] - numbers[i])
    total = total + jump

    if numbers[i+1] > numbers[i]:
        up = up + 1
    elif numbers[i+1] < numbers[i]:
        down = down + 1

average = total / (len(numbers) - 1)
percent = ((numbers[-1] - numbers[0]) / numbers[0]) * 100

print("--- REPORT ---")
print("Average jump:", average)
print("Upar:", up, "Neeche:", down)
print("Percent change:", percent, "%")