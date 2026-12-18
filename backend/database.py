import sqlite3
import os

base_path = os.path.dirname(__file__)
db_path = os.path.join(base_path, "water_database.db")

conn = sqlite3.connect(db_path)
cursor = conn.cursor()

cursor.execute("""
CREATE TABLE IF NOT EXISTS predictions (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    district TEXT,
    rainfall REAL,
    groundwater REAL,
    storage REAL,
    demand REAL,
    predicted_availability REAL,
    risk_status TEXT
)
""")

conn.commit()
conn.close()

print("Water Database Created Successfully!")
def save_prediction(district, rainfall, groundwater,
                    storage, demand, prediction, risk_status):

    conn = sqlite3.connect(db_path)
    cursor = conn.cursor()

    cursor.execute("""
    INSERT INTO predictions
    (district, rainfall, groundwater, storage,
     demand, predicted_availability, risk_status)
    VALUES (?, ?, ?, ?, ?, ?, ?)
    """, (district, rainfall, groundwater, storage,
          demand, prediction, risk_status))

    conn.commit()
    conn.close()

    print("Prediction Saved Successfully!")