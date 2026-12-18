print("=== Machine Health Project ===")
print("1. Graph dekho")
print("2. Prediction karo")
print("3. Alert check karo")
print("4. History dekho")

choice = input("Apna number chuno: ")
print("Tune chuna:", choice)
if choice == "1":
    print("Graph wala kaam chalega")
elif choice == "2":
    print("Prediction wala kaam chalega")
elif choice == "3":
    print("Alert wala kaam chalega")
elif choice == "4":
    print("History wala kaam chalega")
else:
    print("Galat number hai")