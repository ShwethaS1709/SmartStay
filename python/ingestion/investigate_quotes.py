import json
import pandas as pd

DATA_PATH = "data/raw/london_listings_2026-12-03.csv.gz"


def investigate_quotes():
    df = pd.read_csv(DATA_PATH, compression="gzip")

    df["price_numeric"] = pd.to_numeric(
        df["price"].astype("string").str.replace(
            r"[$,]", "", regex=True
        ),
        errors="coerce"
    )

    missing_price = df[
        df["price_numeric"].isna() &
        df["price_quote_raw"].notna()
    ].copy()

    quote_results = []

    for _, row in missing_price.iterrows():
        try:
            data = json.loads(row["price_quote_raw"])
            quote = data.get("quote", {})

            quote_results.append({
                "id": row["id"],
                "is_available": quote.get("is_available"),
                "currency": quote.get("currency"),
                "price_per_night": quote.get("price_per_night"),
                "total_price": quote.get("total_price"),
                "is_monthly_priced": quote.get("is_monthly_priced")
            })

        except (json.JSONDecodeError, AttributeError):
            quote_results.append({
                "id": row["id"],
                "is_available": None,
                "currency": None,
                "price_per_night": None,
                "total_price": None,
                "is_monthly_priced": None
            })

    quotes = pd.DataFrame(quote_results)

    print("SMARTSTAY - QUOTE ANALYSIS")
    print("=" * 50)

    print("\nTotal missing-price records with JSON quotes:",
          len(quotes))

    print("\nAvailability:")
    print(quotes["is_available"].value_counts(dropna=False))

    print("\nCurrency:")
    print(quotes["currency"].value_counts(dropna=False))

    print("\nPrice per night availability:")
    print(quotes["price_per_night"].notna().value_counts())

    print("\nTotal price availability:")
    print(quotes["total_price"].notna().value_counts())

    print("\nMonthly pricing:")
    print(quotes["is_monthly_priced"].value_counts(dropna=False))

    print("\nSample quotes containing a price:")
    print(
        quotes[quotes["price_per_night"].notna()]
        .head(10)
        .to_string(index=False)
    )


if __name__ == "__main__":
    investigate_quotes()
