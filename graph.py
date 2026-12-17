import matplotlib.pyplot as plt

labels = ["OK Machine", "FAIL Machine"]
values = [3, 2]

plt.bar(labels, values, color=["green", "red"])
plt.title("Machine Report")
plt.savefig("report.png")
print("Graph ban gaya, report.png file dekho")
