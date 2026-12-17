import random
from sklearn.tree import DecisionTreeClassifier

X = []
y = []

for i in range(200):
    temp = random.randint(60, 100)
    vibration = random.randint(1, 10)
    pressure = random.randint(20, 50)
    if temp > 90 or vibration > 7:
        status = "FAIL"
    else:
        status = "OK"
    X.append([temp, vibration, pressure])
    y.append(status)

model = DecisionTreeClassifier()
model.fit(X, y)
print("Smart Machine seekh gayi!")

tests = [[70,3,30],[95,3,30],[70,9,30],[80,5,40]]
for t in tests:
    print(t, "->", model.predict([t])[0])s