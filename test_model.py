import pickle

with open("model.pkl", "rb") as f:
	model = pickle.load(f)

test_cases = [
	[70, 1, 20],
	[85, 2, 25],
	[90, 5, 30],
	[95, 3, 30],
	[98, 8, 30],
]

for case in test_cases:
	result = model.predict([case])
	print(case, "->", result[0])

print("Saare test ho gaye!")
