import pandas as pd

# Load file
df = pd.read_excel("data/raw/08_investor_transactions.csv.xlsx")

print("Original Shape:", df.shape)

# Transaction type standardization
df["transaction_type"] = (
    df["transaction_type"]
    .astype(str)
    .str.strip()
    .str.title()
)

# Date conversion
df["transaction_date"] = pd.to_datetime(
    df["transaction_date"],
    errors="coerce",
    dayfirst=True
)

# Clean amount column
df["amount_inr"] = (
    df["amount_inr"]
    .astype(str)
    .str.replace("£", "", regex=False)
    .str.replace(",", "", regex=False)
)

df["amount_inr"] = pd.to_numeric(
    df["amount_inr"],
    errors="coerce"
)

# Keep valid amounts only
df = df[df["amount_inr"] > 0]

# KYC cleanup
df["kyc_status"] = (
    df["kyc_status"]
    .astype(str)
    .str.strip()
    .str.title()
)

print("Cleaned Shape:", df.shape)

# Save cleaned file
df.to_csv("investor_transactions_cleaned.csv", index=False)

print("Investor Transactions Cleaning Done")