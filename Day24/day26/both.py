numbers = []

n = int(input("Kitne number? "))

for i in range(n):
    num = int(input("Number likho: "))
    numbers.append(num)

print(numbers)

biggest = 0
big_start = 0
big_end = 0

smallest = 9999
small_start = 0
small_end = 0

for i in range(1, n):
    diff = abs(numbers[i] - numbers[i-1])

    if diff > biggest:
        biggest = diff
        big_start = numbers[i-1]
        big_end = numbers[i]

    if diff < smallest:
        smallest = diff
        small_start = numbers[i-1]
        small_end = numbers[i]

print("Sabse bada:", big_start, "se", big_end, "tak, jump", biggest)
print("Sabse chhota:", small_start, "se", small_end, "tak, jump", smallest)