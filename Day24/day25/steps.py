numbers = []

for i in range(5):
    n = int(input("Number likho: "))
    numbers.append(n)

print(numbers)

up = 0
down = 0

for i in range(1, 5):
    if numbers[i] > numbers[i-1]:
        up = up + 1
    elif numbers[i] < numbers[i-1]:
        down = down + 1

print("Up:", up)
print("Down:", down)
