from sklearn.tree import DecisionTreeClassifier
import pickle

X = [[70, 1, 20], [75, 2, 22], [80, 2, 25], [85, 3, 25], [90, 4, 28], [95, 5, 30], [100, 6, 32], [65, 1, 18]]
y = ["OK", "OK", "OK", "OK", "OK", "FAIL", "FAIL", "OK"]

model = DecisionTreeClassifier()
model.fit(X, y)

with open("model.pkl", "wb") as f:
	pickle.dump(model, f)

print("Model save ho gaya!")
