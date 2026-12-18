import pandas as pd
from sklearn.compose import ColumnTransformer
from sklearn.preprocessing import OneHotEncoder
from sklearn.pipeline import Pipeline
import os
import joblib
from sklearn.ensemble import RandomForestRegressor
# Dataset path
base_path = os.path.dirname(__file__)

dataset_path = os.path.join(
    base_path, "..", "dataset", "water_availability.csv"
)

# Load dataset
data = pd.read_csv(dataset_path)

# Input featuresS
X = data[[
    "District",
    "Rainfall_mm",
    "Groundwater_Level_m",
    "Water_Storage_Percent",
    "Water_Demand_MLD"
]]

y = data["Water_Availability_Percent"]

# Convert district names into numbers
preprocessor = ColumnTransformer(
    transformers=[
        ("district", OneHotEncoder(handle_unknown="ignore"), ["District"])
    ],
    remainder="passthrough"
)

# Create ML pipeline
model = Pipeline(steps=[
    ("preprocessor", preprocessor),
    ("regressor", RandomForestRegressor(
        n_estimators=50,
        random_state=42
    ))
])

# Train model
model.fit(X, y)

# Save model
model_path = os.path.join(
    base_path, "availability_model.pkl"
)

joblib.dump(model, model_path)

print("Water Availability Model Trained Successfully!")
print("Model saved:", model_path)
