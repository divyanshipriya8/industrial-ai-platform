import csv
import random

random.seed(1)
with open("machine_data.csv", "w", newline="") as f:
    writer = csv.writer(f)
    writer.writerow(["temperature", "vibration", "pressure", "result"])
    for i in range(100):
        temp = random.randint(50, 110)
        vib = random.randint(1, 10)
        pres = random.randint(15, 40)
        result = "FAIL" if temp > 93 or vib > 7 else "OK"
        writer.writerow([temp, vib, pres, result])

print("CSV file ban gayi, 100 machine ka data hai")
