import pandas as pd
import joblib
import os
from database import save_prediction
# Load trained AI model
base_path = os.path.dirname(__file__)

model_path = os.path.join(
    base_path,
    "..",
    "ml_models",
    "availability_model.pkl"
)

model = joblib.load(model_path)

# Mayiladuthurai sample input
district = input("Enter District Name: ")
rainfall = float(input("Enter Rainfall (mm): "))
groundwater = float(input("Enter Groundwater Level (m): "))
storage = float(input("Enter Water Storage (%): "))
demand = float(input("Enter Water Demand (MLD): "))

# Predict water availability
input_data = pd.DataFrame([{
    "District": district,
    "Rainfall_mm": rainfall,
    "Groundwater_Level_m": groundwater,
    "Water_Storage_Percent": storage,
    "Water_Demand_MLD": demand
}])

prediction = model.predict(input_data)

print("SMART WATER AVAILABILITY PREDICTION")
print("-----------------------------------")
print("District: district")
print("Rainfall:", rainfall, "mm")
print("Groundwater Level:", groundwater, "m")
print("Water Storage:", storage, "%")
print("Water Demand:", demand, "MLD")
print("-----------------------------------")
print("Predicted Water Availability:", round(prediction[0], 2), "%")

# Water Availability Risk Classification

if prediction[0] >= 70:
    status = "HIGH WATER AVAILABILITY"
    risk = "LOW SCARCITY RISK"

elif prediction[0] >= 40:
    status = "MODERATE WATER AVAILABILITY"
    risk = "MEDIUM SCARCITY RISK"

else:
    status = "LOW WATER AVAILABILITY"
    risk = "HIGH SCARCITY RISK"

print("Water Status:", status)
print("Scarcity Risk:", risk)
save_prediction(
    district,
    rainfall,
    groundwater,
    storage,
    demand,
    round(prediction[0], 2),
    risk
)