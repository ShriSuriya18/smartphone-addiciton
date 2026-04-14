import pandas as pd
from sklearn.tree import DecisionTreeClassifier
import joblib

data = {
    "time_spent": [30, 60, 120, 200, 300],
    "age": [10, 15, 20, 30, 50],
    "addiction": ["Low", "Low", "Moderate", "High", "High"]
}

df = pd.DataFrame(data)

X = df[["time_spent", "age"]]
y = df["addiction"]

model = DecisionTreeClassifier()
model.fit(X, y)

joblib.dump(model, "advanced_model.pkl")

print("Advanced model saved!")