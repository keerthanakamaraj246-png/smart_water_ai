
import pandas as pd
from sklearn.tree import DecisionTreeClassifier

# Sample Water Quality Dataset
data = {
    "pH": [7.0, 7.2, 6.8, 5.0, 9.5, 7.5, 4.5, 8.0],
    "turbidity": [2, 3, 1, 10, 12, 4, 15, 2],
    "quality": [
        "Good", "Good", "Good", "Bad",
        "Bad", "Good", "Bad", "Good"
    ]
}

df = pd.DataFrame(data)

X = df[["pH", "turbidity"]]
y = df["quality"]

# Train AI Model
model = DecisionTreeClassifier()
model.fit(X, y)

print("SMART WATER AI")
print("Machine Learning Model Trained Successfully!")
import joblib

import os

model_path = os.path.join(os.path.dirname(__file__), "..", "ml_models", "water_model.pkl")
joblib.dump(model, model_path)

print("AI Model Saved Successfully!")