import subprocess
import sys
from pathlib import Path

base = Path(__file__).resolve().parent.parent

graph = base / "day18_graph" / "graph.py"
predict = base / "day9_prediction" / "predict.py"
alert = base / "day15_alert" / "alert.py"
history = base / "day17_history" / "history.py"

while True:
    print("=== Machine Health Project ===")
    print("1. Graph dekho")
    print("2. Prediction karo")
    print("3. Alert check karo")
    print("4. History dekho")
    print("5. Band karo")

    choice = input("Apna number chuno: ")

    if choice == "1":
        subprocess.run([sys.executable, str(graph)], cwd=base)
    elif choice == "2":
        subprocess.run([sys.executable, str(predict)], cwd=base)
    elif choice == "3":
        subprocess.run([sys.executable, str(alert)], cwd=base)
    elif choice == "4":
        subprocess.run([sys.executable, str(history)], cwd=base)
    elif choice == "5":
        print("Band ho raha hai")
        break
    else:
        print("Galat number hai")
        