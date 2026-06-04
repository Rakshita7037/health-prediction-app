import pandas as pd
import numpy as np

np.random.seed(42)

data = []

for i in range(1000):
    glucose = np.random.randint(70, 251)
    haemoglobin = round(np.random.uniform(8, 18), 1)
    cholesterol = np.random.randint(120, 301)

    if glucose > 140 and cholesterol > 200:
        remark = "High diabetes and cardiovascular risk"
    elif glucose > 140:
        remark = "Possible diabetes risk"
    elif haemoglobin < 12:
        remark = "Possible anemia risk"
    elif cholesterol > 200:
        remark = "Possible cardiovascular risk"
    else:
        remark = "Health parameters appear normal"

    data.append({
        "glucose": glucose,
        "haemoglobin": haemoglobin,
        "cholesterol": cholesterol,
        "remarks": remark
    })

df = pd.DataFrame(data)
df.to_csv("health_training_data.csv", index=False)

print("Sample data generated: health_training_data.csv")