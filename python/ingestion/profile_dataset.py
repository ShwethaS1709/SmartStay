
import pandas as pd

DATA_PATH = "data/raw/london_listings_2026-12-03.csv.gz"


def profile_dataset():
    print("SMARTSTAY - DATA QUALITY PROFILING")
    print("=" * 50)

    df = pd.read_csv(DATA_PATH, compression="gzip")

    # 1. Dataset overview
    print("\n1. DATASET OVERVIEW")
    print("Rows:", df.shape[0])
    print("Columns:", df.shape[1])

    # 2. Missing value analysis
    missing = pd.DataFrame({
        "missing_count": df.isnull().sum(),
        "missing_percentage": (df.isnull().mean() * 100).round(2)
    })

    missing = missing.sort_values(
        by="missing_percentage",
        ascending=False
    )

    print("\n2. TOP 20 COLUMNS WITH MISSING VALUES")
    print(missing.head(20).to_string())

    # 3. Completely empty columns
    empty_columns = missing[
        missing["missing_percentage"] == 100
    ]

    print("\n3. COMPLETELY EMPTY COLUMNS")
    print(empty_columns.index.tolist())

    # 4. Duplicate checks
    print("\n4. DUPLICATE CHECKS")
    print("Duplicate listing IDs:", df["id"].duplicated().sum())
    print("Duplicate complete rows:", df.duplicated().sum())

    # 5. Sample business attributes
    print("\n5. SAMPLE LISTING DATA")

    sample_columns = [
        "id",
        "name",
        "neighbourhood_cleansed",
        "property_type",
        "room_type",
        "accommodates",
        "price",
        "number_of_reviews",
        "review_scores_rating"
    ]

    print(df[sample_columns].head(10).to_string(index=False))

    # 6. Numeric statistics
    print("\n6. NUMERIC COLUMN STATISTICS")
    print(df[["accommodates", "number_of_reviews",
              "review_scores_rating"]].describe())


if __name__ == "__main__":
    profile_dataset()