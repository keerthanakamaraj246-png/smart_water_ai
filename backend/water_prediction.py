
def predict_water_status(ph, turbidity, temperature):
    if 6.5 <= ph <= 8.5 and turbidity <= 5:
        return "Water Quality: GOOD"
    else:
        return "Water Quality: NEEDS TREATMENT"


# Test the prediction
ph = 7.2
turbidity = 2.0
temperature = 28

result = predict_water_status(ph, turbidity, temperature)

print("SMART WATER AI")
print("District: Mayiladuthurai")
print("pH:", ph)
print("Turbidity:", turbidity)
print("Temperature:", temperature)
print(result)
