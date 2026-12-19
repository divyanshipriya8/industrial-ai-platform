import subprocess
import sys

while True:
    print("=== Machine Health Project ===")
    print("1. Graph dekho")
    print("2. Prediction karo")
    print("3. Alert check karo")
    print("4. History dekho")
    print("5. Band karo")

    choice = input("Apna number chuno: ")

    if choice == "1":
        subprocess.run([sys.executable, "graph.py"])
    elif choice == "2":
        subprocess.run([sys.executable, "predict.py"])
    elif choice == "3":
        subprocess.run([sys.executable, "alert.py"])
    elif choice == "4":
        subprocess.run([sys.executable, "history.py"])
    elif choice == "5":
        print("Band ho raha hai")
        break
    else:
        print("Galat number hai")