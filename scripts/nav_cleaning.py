import pandas as pd

# Load NAV History file
df = pd.read_excel("data/raw/02_nav_history.csv.xlsx")

print("Original Shape:", df.shape)

# Convert date column to datetime
df["date"] = pd.to_datetime(df["date"], errors="coerce")

# Sort by AMFI code and date
df = df.sort_values(["amfi_code", "date"])

# Remove duplicate rows
df = df.drop_duplicates()

# Forward fill missing NAV values
df["nav"] = df.groupby("amfi_code")["nav"].ffill()

# Keep only valid NAV values
df = df[df["nav"] > 0]

print("Cleaned Shape:", df.shape)

# Save cleaned file
df.to_csv("nav_history_cleaned.csv", index=False)

print("NAV Cleaning Done")