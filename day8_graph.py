import matplotlib.pyplot as plt

temperature = [70, 85, 90, 95, 98]
result = [0, 0, 0, 1, 1]

plt.scatter(temperature, result)
plt.xlabel("Temperature")
plt.ylabel("0 = OK, 1 = FAIL")
plt.title("Temperature badha to Machine FAIL")
plt.savefig("graph.png")
plt.show()

print("Graph ban gaya!")