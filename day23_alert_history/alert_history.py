import csv
from datetime import datetime
from pathlib import Path

file_path = Path(__file__).parent / "alert_history.csv"

while True:
	print("=== Alert History ===")
	print("1. Temperature check karo")
	print("2. History dekho")
	print("3. Band karo")

	choice = input("Apna number chuno: ")

	if choice == "1":
		try:
			temp = int(input("Temperature daalo: "))
		except ValueError:
			print("Galat hai, sirf number daalo")
			continue

		if temp > 90:
			status = "DANGER"
		elif temp > 70:
			status = "WARNING"
		else:
			status = "OK"

		print("Machine status:", status)

		new_file = not file_path.exists()
		with open(file_path, "a", newline="") as f:
			writer = csv.writer(f)
			if new_file:
				writer.writerow(["date_time", "temperature", "status"])
			writer.writerow([datetime.now(), temp, status])

		print("History me save ho gaya")

	elif choice == "2":
		if not file_path.exists():
			print("Abhi history khali hai")
		else:
			with open(file_path, "r") as f:
				print(f.read())

	elif choice == "3":
		print("Band ho raha hai")
		break

	else:
		print("Galat number hai")
