import pandas as pd

fraud = pd.read_csv("data/fraud_data.csv")
upi = pd.read_csv("data/upi_data.csv")

print("Fraud Dataset:")
print(fraud.head())

print("\nUPI Dataset:")
print(upi.head())
print("\nFraud Columns:")
print(fraud.columns)

print("\nUPI Columns:")
print(upi.columns)