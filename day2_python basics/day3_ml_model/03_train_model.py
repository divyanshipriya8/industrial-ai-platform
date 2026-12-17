import random
from sklearn.tree import DecisionTreeClassifier

# 1. Data banana (kal wala)
X = []  # temp
y = []  # FAIL / OK

for i in range(100):
    temp = random.randint(60, 100)
    status = "FAIL" if temp > 90 else "OK"
    X.append([temp])
    y.append(status)

# 2. Machine ko sikhana
model = DecisionTreeClassifier()
model.fit(X, y)

print("Machine seekh gayi!")

# 3. Machine se puchna
for test_temp in [65, 85, 95, 99]:
    result = model.predict([[test_temp]])
    print(test_temp, "->", result[0])
    