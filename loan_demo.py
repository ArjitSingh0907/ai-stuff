from sklearn.tree import DecisionTreeClassifier

# 1. Past Labeled Data (exact same bank loan example!)
# Features (X): [CIBIL Score, Property (Lakhs), Bank Balance (Lakhs)]
X = [
    [812, 120, 6.4],   # Aarav  -> Approved
    [545,   0, 0.38],  # Priya  -> Rejected
    [760,  85, 4.8],   # Rahul  -> Approved
    [698,  40, 2.1],   # Sneha  -> Approved
    [512,  12, 0.22],  # Vikram -> Rejected
    [790, 200, 9.5],   # Ananya -> Approved
    [601,   0, 0.65],  # Karan  -> Rejected
    [512,  12, 0.22],  # Anaya -> Rejected
    [790, 200, 9.5],   # Kiran -> Approved
    [601,   0, 0.65],  # Anshu  -> Rejected
]
# Labels (y): 1 = Approved, 0 = Rejected
y = [1, 0, 1, 1, 0, 1, 0, 0, 1, 0]

# 2. Training – model learns the pattern from data
model = DecisionTreeClassifier(random_state=42)
model.fit(X, y)

# 3. Inference – predict for brand-new unseen applicants
rohan = [[780, 85, 4.8]] 
risky = [[520,  0, 0.25]]
tricky = [[100, 85, 4.8]] 
taran = [[210,  0, 0.25]]
tarishna = [[320, 85, 4.8]] 
karma = [[870,  100, 5.0]]
karm = [[200,  34, 3.4]]

print("Rohan Loan Status :", "Approved" if model.predict(rohan)[0] == 1 else "Rejected")
print("Risky Loan Status :", "Approved" if model.predict(risky)[0] == 1 else "Rejected")
print("Tricky Loan Status :", "Approved" if model.predict(tricky)[0] == 1 else "Rejected")
print("Taran Loan Status :", "Approved" if model.predict(taran)[0] == 1 else "Rejected")
print("Tarishna Loan Status :", "Approved" if model.predict(tarishna)[0] == 1 else "Rejected")
print("Karma Loan Status :", "Approved" if model.predict(karma)[0] == 1 else "Rejected")
print("Karm Loan Status :", "Approved" if model.predict(karm)[0] == 1 else "Rejected")