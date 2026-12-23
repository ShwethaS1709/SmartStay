
import json
import pandas as pd

DATA_PATH = "data/raw/london_listings_2026-12-03.csv.gz"


def investigate_anomalies():
    df = pd.read_csv(DATA_PATH, compression="gzip")

    # Convert price to numeric
    df["price_numeric"] = pd.to_numeric(
        df["price"].astype("string").str.replace(
            r"[$,]", "", regex=True
        ),
        errors="coerce"
    )

    print("SMARTSTAY - ANOMALY INVESTIGATION")
    print("=" * 50)

    # 1. Extremely high prices
    print("\n1. HIGH PRICE LISTINGS")

    print("Prices above £1,000:")
    print(df.loc[
        df["price_numeric"] > 1000,
        ["id", "name", "price", "room_type", "property_type"]
    ].head(10).to_string(index=False))

    print("\nNumber of listings above £1,000:",
          (df["price_numeric"] > 1000).sum())

    # 2. Zero ratings
    print("\n2. ZERO RATING RECORDS")

    print(df.loc[
        df["review_scores_rating"] == 0,
        ["id", "name", "number_of_reviews",
         "review_scores_rating"]
    ].to_string(index=False))

    # 3. Ratings without reviews
    print("\n3. RATINGS WITHOUT REVIEWS")

    print(df.loc[
        (df["number_of_reviews"] == 0) &
        (df["review_scores_rating"].notna()),
        ["id", "name", "number_of_reviews",
         "review_scores_rating"]
    ].head(10).to_string(index=False))

    # 4. Investigate JSON price quotes
    print("\n4. PRICE QUOTE JSON INVESTIGATION")

    missing_price_quotes = df.loc[
        df["price_numeric"].isna() &
        df["price_quote_raw"].notna(),
        ["id", "price", "price_quote_raw"]
    ]

    print("Missing regular price but JSON quote exists:",
          len(missing_price_quotes))

    if not missing_price_quotes.empty:
        sample = missing_price_quotes.iloc[0]

        quote_data = json.loads(sample["price_quote_raw"])
        quote = quote_data.get("quote", {})

        print("\nExample JSON quote fields:")
        for key, value in quote.items():
            print(f"{key}: {value}")


if __name__ == "__main__":
    investigate_anomalies()