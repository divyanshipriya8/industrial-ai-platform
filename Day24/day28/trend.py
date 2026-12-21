numbers = [10, 30, 25, 40, 35]

up = 0
down = 0

for i in range(len(numbers) - 1):
    if numbers[i+1] > numbers[i]:
        up = up + 1
    elif numbers[i+1] < numbers[i]:
        down = down + 1

print("Upar gaya:", up, "baar")
print("Neeche gaya:", down, "baar")