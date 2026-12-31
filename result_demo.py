from sklearn.tree import DecisionTreeClassifier, export_text

# 1. Past labeled data
# Features: [Study Hours/Day, Attendance %, Previous Internal Marks (out of 30)]
X = [
    [5, 85, 25],  # Pass
    [1, 40, 10],  # Fail
    [4, 50, 22],  # Fail  (studied well, but low attendance!)
    [1, 90, 24],  # Pass  (low study, but high attendance + good internals)
    [3, 80, 12],  # Pass
    [2, 60, 15],  # Fail
    [6, 75, 28],  # Pass
    [0, 50, 8],   # Fail
    [3, 45, 26],  # Fail
    [2, 85, 19],  # Pass
]
# 1 = Pass, 0 = Fail
y = [1, 0, 0, 1, 1, 0, 1, 0, 0, 1]

# 2. Train the Decision Tree
model = DecisionTreeClassifier(random_state=42)
model.fit(X, y)

# 3. Predict for new students
aryan = [[4, 82, 20]]
kabir = [[5, 68, 27]]
meera = [[1, 88, 18]]

print("Aryan Result Status :", "Pass" if model.predict(aryan)[0] == 1 else "Fail")
print("Kabir Result Status :", "Pass" if model.predict(kabir)[0] == 1 else "Fail")
print("Meera Result Status :", "Pass" if model.predict(meera)[0] == 1 else "Fail")

# 4. See the exact rules the tree built
print("\nTree Rules:")
print(export_text(model, feature_names=["Study_Hrs", "Attendance", "Internals"]))