
import pandas as pd

DATA_PATH = "data/raw/london_listings_2026-12-03.csv.gz"


def investigate_data():
    df = pd.read_csv(DATA_PATH, compression="gzip")

    print("SMARTSTAY - DATA INVESTIGATION")
    print("=" * 50)

    # 1. Price investigation
    print("\n1. PRICE INVESTIGATION")
    print("Price data type:", df["price"].dtype)
    print("Available prices:", df["price"].notna().sum())
    print("Missing prices:", df["price"].isna().sum())

    print("\nSample original prices:")
    print(df["price"].dropna().head(10).tolist())

    numeric_price = pd.to_numeric(
        df["price"].astype("string")
        .str.replace(r"[$,]", "", regex=True),
        errors="coerce"
    )

    print("\nNumeric price statistics:")
    print(numeric_price.describe())

    print("Prices that could not be converted:",
          (df["price"].notna() & numeric_price.isna()).sum())

    # 2. Rating investigation
    print("\n2. RATING INVESTIGATION")
    print("Missing ratings:", df["review_scores_rating"].isna().sum())
    print("Zero ratings:",
          (df["review_scores_rating"] == 0).sum())

    print("Ratings below zero:",
          (df["review_scores_rating"] < 0).sum())

    print("Ratings above five:",
          (df["review_scores_rating"] > 5).sum())

    print("\nRating distribution:")
    print(df["review_scores_rating"].value_counts(
        dropna=False
    ).sort_index().head(15))

    # 3. Reviews and ratings relationship
    print("\n3. REVIEWS AND RATINGS")

    print("Listings with reviews but no rating:",
          ((df["number_of_reviews"] > 0) &
           (df["review_scores_rating"].isna())).sum())

    print("Listings without reviews but with rating:",
          ((df["number_of_reviews"] == 0) &
           (df["review_scores_rating"].notna())).sum())

    # 4. Listing source investigation
    print("\n4. LISTING SOURCES")
    print(df["source"].value_counts(dropna=False))

    # 5. Additional price information
    print("\n5. PRICE QUOTE RAW SAMPLE")
    if "price_quote_raw" in df.columns:
        print(df["price_quote_raw"].dropna().head(5).tolist())


if __name__ == "__main__":
    investigate_data()