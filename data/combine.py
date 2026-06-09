import pandas as pd
import numpy as np
import os

fraud = pd.read_csv("data/fraud_data.csv")
upi = pd.read_csv("data/upi_data.csv")

print("✅ Datasets Loaded")

fraud = fraud[["amount", "type", "isFraud"]]
upi = upi[["Amount", "MerchantCategory", "BankName", "FraudFlag"]]

upi.rename(columns={
    "Amount": "amount",
    "MerchantCategory": "category",
    "FraudFlag": "upi_fraud"
}, inplace=True)

fraud = fraud.dropna().drop_duplicates()
upi = upi.dropna().drop_duplicates()

min_len = min(len(fraud), len(upi))
fraud = fraud.head(min_len)
upi = upi.head(min_len)

df = pd.concat([fraud.reset_index(drop=True),
                upi.reset_index(drop=True)], axis=1)

df = df.loc[:, ~df.columns.duplicated()]

# Features
df["is_unknown_user"] = np.random.choice([0, 1], size=len(df), p=[0.7, 0.3])
df["transaction_hour"] = np.random.randint(0, 24, size=len(df))
df["is_unusual_time"] = df["transaction_hour"].apply(lambda x: 1 if x >= 22 or x <= 6 else 0)

locations = ["hyderabad", "mumbai", "delhi", "bangalore"]
df["location"] = np.random.choice(locations, size=len(df))
df["is_unusual_location"] = df["location"].apply(lambda x: 0 if x == "hyderabad" else 1)

def calculate_risk(row):
    score = 0

    if row["is_unknown_user"]:
        score += 20

    if row["amount"] > 20000:
        score += 30
    elif row["amount"] > 5000:
        score += 15

    if row["is_unusual_time"]:
        score += 15

    if row["is_unusual_location"]:
        score += 15

    if score >= 70:
        return "HIGH"
    elif score >= 40:
        return "MEDIUM"
    else:
        return "LOW"

df["risk_level"] = df.apply(calculate_risk, axis=1)

# Save
output = "data/final_dataset.csv"

try:
    if os.path.exists(output):
        os.remove(output)

    df.to_csv(output, index=False)
    print("🎉 Final Dataset Saved")

except PermissionError:
    print("❌ Close CSV file and rerun")

print(df.head())