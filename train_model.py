import pandas as pd
from sklearn.tree import DecisionTreeClassifier
import joblib

data = {
    "time_spent": [30, 60, 120, 200, 300, 45, 80, 150],
    "addiction": ["Low", "Low", "Moderate", "High", "High", "Low", "Moderate", "High"]
}

df = pd.DataFrame(data)

X = df[["time_spent"]]
y = df["addiction"]

model = DecisionTreeClassifier()
model.fit(X, y)

joblib.dump(model, "model.pkl")

print("Model trained and saved!")