import pickle

with open("model.pkl", "rb") as f:
	model = pickle.load(f)

temperature = int(input("Temperature likho: "))
vibration = int(input("Vibration likho: "))
pressure = int(input("Pressure likho: "))

result = model.predict([[temperature, vibration, pressure]])
print("Result:", result[0])
