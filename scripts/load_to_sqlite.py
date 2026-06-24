import pandas as pd
from sqlalchemy import create_engine

# SQLite Database
engine = create_engine("sqlite:///bluestock_mf.db")

# Load cleaned files
nav_df = pd.read_csv("nav_history_cleaned.csv")
txn_df = pd.read_csv("investor_transactions_cleaned.csv")
perf_df = pd.read_csv("scheme_performance_cleaned.csv")

# Load into SQLite
nav_df.to_sql("fact_nav", engine, if_exists="replace", index=False)

txn_df.to_sql(
    "fact_transactions",
    engine,
    if_exists="replace",
    index=False
)

perf_df.to_sql(
    "fact_performance",
    engine,
    if_exists="replace",
    index=False
)

print("Database Loaded Successfully")

print("NAV Rows:", len(nav_df))
print("Transaction Rows:", len(txn_df))
print("Performance Rows:", len(perf_df))