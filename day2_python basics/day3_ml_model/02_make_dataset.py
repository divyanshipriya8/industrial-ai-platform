 # Machine ko sikhane ke liye data
import random

for i in range(1, 21):
	temp = random.randint(60, 100)
	if temp > 90:
		status = "FAIL"
	else:
		status = "OK"
	print(temp, "->", status)
