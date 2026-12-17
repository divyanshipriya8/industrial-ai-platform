## Machine Failure Prediction

Day 5: User se Temperature, Vibration, Pressure leke FAIL ya OK predict kiya
Day 6: Model ko model.pkl file me save kiya, phir load karke prediction kiya
Day 7: RandomForest model use kiya confidence ke liye

### Test Results (test_model.py se check kiya)
- [70, 1, 20] -> OK
- [85, 2, 25] -> OK
- [90, 5, 30] -> OK
- [95, 3, 30] -> FAIL
- [98, 8, 30] -> FAIL
## Day 8 - Graph
Temperature badhne par machine FAIL hoti hai.
![Graph](graph.png)
## Day 9 - User Input Prediction
User khud Temperature, Vibration, Pressure daalta hai.
Garam machine par FAIL, thandi par OK aata hai.
File: day9_prediction/predict.py
