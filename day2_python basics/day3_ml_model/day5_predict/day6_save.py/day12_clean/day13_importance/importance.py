from sklearn.ensemble import RandomForestClassifier
import random

random.seed(1)
X, y = [], []
for i in range(100):
    temp = random.randint(50, 110)
    vib = random.randint(1, 10)
    pres = random.randint(15, 40)
    X.append([temp, vib, pres])
    y.append("FAIL" if temp > 93 or vib > 7 else "OK")

model = RandomForestClassifier()
model.fit(X, y)

print("Temperature, Vibration, Pressure")
print(model.feature_importances_)
