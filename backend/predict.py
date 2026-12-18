

import os
import joblib

model_path = os.path.join(
    os.path.dirname(__file__),
    "..",
    "ml_models",
    "water_model.pkl"
)

model = joblib.load(model_path)

ph = 7.2
turbidity = 2.0

result = model.predict([[ph, turbidity]])

print("SMART WATER AI")
print("pH:", ph)
print("Turbidity:", turbidity)
print("Predicted Water Quality:", result[0])
