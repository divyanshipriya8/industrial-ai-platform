from sklearn.ensemble import RandomForestClassifier
from sklearn.model_selection import train_test_split
from sklearn.metrics import accuracy_score
import random

random.seed(1)
X, y = [], []
for i in range(100):
    temp = random.randint(50, 110)
    vib = random.randint(1, 10)
    pres = random.randint(15, 40)
    X.append([temp, vib, pres])
    y.append("FAIL" if temp > 93 or vib > 7 else "OK")

X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.3, random_state=1)
model = RandomForestClassifier()
model.fit(X_train, y_train)
result = model.predict(X_test)
print("Accuracy:", accuracy_score(y_test, result))