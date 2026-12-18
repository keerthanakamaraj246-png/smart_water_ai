from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
import joblib
import os
import pandas as pd
from backend.database import save_prediction
from backend.chatbot import water_chatbot
app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)

base_path = os.path.dirname(__file__)
model_path = os.path.join(
    base_path, "..", "ml_models", "availability_model.pkl"
)

model = joblib.load(model_path)


class WaterData(BaseModel):
    district: str
    rainfall: float
    groundwater: float
    storage: float
    demand: float


@app.get("/")
def home():
    return {"message": "Smart Water Availability API is Running!"}


@app.post("/predict")
def predict_water(data: WaterData):

    input_data = pd.DataFrame([{
        "District": data.district,
        "Rainfall_mm": data.rainfall,
        "Groundwater_Level_m": data.groundwater,
        "Water_Storage_Percent": data.storage,
        "Water_Demand_MLD": data.demand
    }])

    prediction = float(model.predict(input_data)[0])
    if prediction >= 70:
        status = "HIGH WATER AVAILABILITY"
        risk = "LOW SCARCITY RISK"
        explanation = "Water availability is high based on the model prediction."
        suggestion = "Continue responsible water usage and rainwater harvesting."

    elif prediction >= 40:
        status = "MODERATE WATER AVAILABILITY"
        risk = "MEDIUM SCARCITY RISK"
        explanation = "Water availability is moderate based on the model prediction."
        suggestion = "Save water and monitor groundwater and storage levels."

    else:
        status = "LOW WATER AVAILABILITY"
        risk = "HIGH SCARCITY RISK"
        explanation = "Water availability is low based on the model prediction."
        suggestion = "Reduce unnecessary water usage and improve rainwater harvesting."


    
    save_prediction(
        data.district,
        data.rainfall,
        data.groundwater,
        data.storage,
        data.demand,
        round(prediction, 2),
        risk
)
    return {
        "district": data.district,
        "predicted_availability": round(prediction, 2),
        "water_status": status,
        "scarcity_risk": risk,
        "explanation": explanation,
        "suggestion": suggestion
    }
import sqlite3

@app.get("/history")
def get_history():

    base_path = os.path.dirname(__file__)
    db_path = os.path.join(base_path, "water_database.db")

    conn = sqlite3.connect(db_path)
    cursor = conn.cursor()

    cursor.execute("SELECT * FROM predictions")

    rows = cursor.fetchall()

    conn.close()

    return {"prediction_history": rows}
class ChatRequest(BaseModel):
    question: str


@app.post("/chat")
def chat(data: ChatRequest):
    answer = water_chatbot(data.question)

    return {
        "question": data.question,
        "answer": answer
    }