import pandas as pd
import os

file_path = os.path.join(
    os.path.dirname(__file__),
    "..",
    "dataset",
    "water_availability.csv"
)

data = pd.read_csv(file_path)

print("WATER AVAILABILITY DATASET")
print(data)
print("\nDataset Shape:", data.shape)