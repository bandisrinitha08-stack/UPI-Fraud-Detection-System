import pandas as pd
import matplotlib.pyplot as plt

# -----------------------------
# LOAD DATASET
# -----------------------------
df = pd.read_csv("data/final_dataset.csv")

print("✅ Data Loaded Successfully\n")
print(df.head())

print("\n📊 Dataset Info:")
print(df.info())

print("\n📈 Statistical Summary:")
print(df.describe())

# -----------------------------
# RISK DISTRIBUTION
# -----------------------------
plt.figure()
df["risk_level"].value_counts().plot(kind="bar")
plt.title("Risk Level Distribution")
plt.xlabel("Risk Level")
plt.ylabel("Count")
plt.show()

# -----------------------------
# AMOUNT VS RISK
# -----------------------------
# -----------------------------
# AMOUNT VS RISK (IMPROVED)
# -----------------------------
plt.figure()

avg_amount = df.groupby("risk_level")["amount"].mean()

avg_amount.plot(kind="bar")

plt.title("Average Amount vs Risk Level")
plt.xlabel("Risk Level")
plt.ylabel("Average Amount")
plt.xticks(rotation=0)

plt.show()
# -----------------------------
# TIME VS RISK (FIXED)
# -----------------------------
# -----------------------------
# TIME CATEGORY VS RISK (CLEAR)
# -----------------------------
plt.figure()

# Create simple time groups
df["time_category"] = df["transaction_hour"].apply(
    lambda x: "Day (7AM-7PM)" if 7 <= x < 19 else
              "Evening (7PM-9PM)" if 19 <= x < 21 else
              "Night (9PM-7AM)"
)

df.groupby("time_category")["risk_level"].value_counts().unstack().plot(kind="bar")

plt.title("Time Category vs Risk Level")
plt.xlabel("Time Category")
plt.ylabel("Count")
plt.xticks(rotation=0)

plt.show()

# -----------------------------
# UNKNOWN USER VS RISK
# -----------------------------
plt.figure()
df.groupby("is_unknown_user")["risk_level"].value_counts().unstack().plot(kind="bar")
plt.title("Unknown User vs Risk")
plt.xlabel("Is Unknown User (0 = No, 1 = Yes)")
plt.ylabel("Count")
plt.show()

# -----------------------------
# UNUSUAL TIME VS RISK
# -----------------------------
plt.figure()
df.groupby("is_unusual_time")["risk_level"].value_counts().unstack().plot(kind="bar")
plt.title("Unusual Time vs Risk")
plt.xlabel("Is Unusual Time (0 = No, 1 = Yes)")
plt.ylabel("Count")
plt.show()

# -----------------------------
# LOCATION VS RISK
# -----------------------------
plt.figure()
df.groupby("is_unusual_location")["risk_level"].value_counts().unstack().plot(kind="bar")
plt.title("Unusual Location vs Risk")
plt.xlabel("Is Unusual Location (0 = No, 1 = Yes)")
plt.ylabel("Count")
plt.show()

print("\n🎉 EDA COMPLETED SUCCESSFULLY")