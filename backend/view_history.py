import sqlite3
import os

base_path = os.path.dirname(__file__)
db_path = os.path.join(base_path, "water_database.db")

conn = sqlite3.connect(db_path)
cursor = conn.cursor()

cursor.execute("SELECT * FROM predictions")

rows = cursor.fetchall()

print("WATER PREDICTION HISTORY")
print("------------------------")

for row in rows:
    print(row)

conn.close()