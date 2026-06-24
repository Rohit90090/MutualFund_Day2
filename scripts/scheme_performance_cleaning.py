import pandas as pd

# Load file
df = pd.read_excel("data/raw/07_scheme_performance.csv.xlsx")

print("Original Shape:", df.shape)

# Return columns
return_cols = [
    "return_1yr_pct",
    "return_3yr_pct",
    "return_5yr_pct"
]

for col in return_cols:
    df[col] = pd.to_numeric(df[col], errors="coerce")

# Expense ratio
df["expense_ratio_pct"] = pd.to_numeric(
    df["expense_ratio_pct"],
    errors="coerce"
)

# Flag expense ratio anomalies
anomalies = df[
    (df["expense_ratio_pct"] < 0.1) |
    (df["expense_ratio_pct"] > 2.5)
]

print("Expense Ratio Anomalies:")
print(len(anomalies))

print("Cleaned Shape:", df.shape)

# Save cleaned file
df.to_csv("scheme_performance_cleaned.csv", index=False)

print("Scheme Performance Cleaning Done")