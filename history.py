from datetime import datetime

temp = int(input("Temperature daal: "))
result = "FAIL" if temp > 93 else "OK"
time_now = datetime.now()

with open("history.txt", "a") as f:
    f.write(str(time_now) + " Temperature " + str(temp) + " " + result + "\n")

print("History me save ho gaya:", result)

