import random
from sklearn.tree import DecisionTreeClassifier

X, y = [], []
for i in range(200):
    temp = random.randint(60, 100)
    vibration = random.randint(1, 10)
    pressure = random.randint(20, 50)
    status = "FAIL" if temp > 90 or vibration > 7 else "OK"
    X.append([temp, vibration, pressure])
    y.append(status)

model = DecisionTreeClassifier()
model.fit(X, y)
print("Machine taiyaar hai!")

temp = int(input("Temperature batao: "))
vibration = int(input("Vibration batao (1-10): "))
pressure = int(input("Pressure batao: "))

result = model.predict([[temp, vibration, pressure]])[0]
print("Prediction:", result)