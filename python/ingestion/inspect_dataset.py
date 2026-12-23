import pandas as pd

DATA_PATH = "data/raw/london_listings_2026-12-03.csv.gz"


def inspect_dataset():
    print("SMARTSTAY - DATASET INSPECTION")
    print("=" * 40)

    df = pd.read_csv(DATA_PATH, compression="gzip")

    print("\nDataset Shape:")
    print(df.shape)

    print("\nFirst 5 Records:")
    print(df.head())

    print("\nColumn Names:")
    print(df.columns.tolist())

    print("\nData Types:")
    print(df.dtypes)

    print("\nTotal Rows:", len(df))
    print("Total Columns:", len(df.columns))

    print("\nMissing Values:")
    print(df.isnull().sum().sort_values(ascending=False).head(20))

    print("\nDuplicate Listing IDs:", df["id"].duplicated().sum())

    print("\nColumn Names:")
    for column in df.columns:
        print(column)

if __name__ == "__main__":
    inspect_dataset()