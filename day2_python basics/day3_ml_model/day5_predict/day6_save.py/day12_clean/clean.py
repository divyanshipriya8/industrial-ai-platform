data = [
    [60, 1, 20],
    [None, 2, 25],
    [95, 8, 30],
    [70, None, 22],
    [85, 2, 25],
    [100, 9, 35],
]

clean_data = []
for row in data:
    if None not in row:
        clean_data.append(row)

print("Pehle data tha:", len(data))
print("Saaf data bacha:", len(clean_data))
print(clean_data)