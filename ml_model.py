import joblib

model = joblib.load("advanced_model.pkl")

def predict_addiction(time_spent: int, age: int):
    return model.predict([[time_spent, age]])[0]