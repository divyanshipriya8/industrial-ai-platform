import pickle

with open("model.pkl", "rb") as f:
    model = pickle.load(f)

print("Save wala model load ho gaya!")

temp = float(input("Temperature batao: "))
vib = float(input("Vibration batao: "))
pres = float(input("Pressure batao: "))

result = model.predict([[temp, vib, pres]])
print("Prediction:", result[0])
