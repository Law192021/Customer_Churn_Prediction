
import pandas as pd
import joblib
import os

model = joblib.load("notebooks/models/xgboost_model.joblib")

input_file = "new_customers.csv"

new_data = pd.read_csv(input_file)

predictions = model.predict(new_data)
probabilities = model.predict_proba(new_data)[:, 1]

new_data["Churn_Prediction"] = predictions
new_data["Churn_Probability"] = probabilities

os.makedirs("results", exist_ok=True)
new_data.to_csv("results/predictions.csv", index=False)

print("Predictions Generated Successfully!")
print(new_data[["Churn_Prediction", "Churn_Probability"]].head())
print("Saved: results/predictions.csv")
