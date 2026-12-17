machines = [
    ["Machine 1", 60],
    ["Machine 2", 100],
    ["Machine 3", 88],
    ["Machine 4", 55],
    ["Machine 5", 97],
]

for name, temp in machines:
    if temp > 93:
        print(name, temp, "FAIL")
    else:
        print(name, temp, "OK")
        