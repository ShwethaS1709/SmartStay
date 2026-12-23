
import pandas as pd

file_path = "data/processed/london_listings_cleaned.csv"

df = pd.read_csv(file_path)

print("SmartStay - Processed Dataset Validation")
print("----------------------------------------")

print(f"Total records: {len(df):,}")
print(f"Total columns: {len(df.columns)}")

print("\nNew transformation columns:")

columns = [
    "price_numeric",
    "rating_clean",
    "listing_id_missing",
    "listing_id_duplicate"
]

for column in columns:
    print(f"{column}: {column in df.columns}")

print("\nData quality summary:")

print(
    "Missing prices:",
    df["price_numeric"].isna().sum()
)

print(
    "Missing cleaned ratings:",
    df["rating_clean"].isna().sum()
)

print(
    "Missing listing IDs:",
    df["listing_id_missing"].sum()
)

print(
    "Duplicate listing IDs:",
    df["listing_id_duplicate"].sum()
)

print("\nValidation completed!")
