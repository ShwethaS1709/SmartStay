
import pandas as pd

from python.transformations.clean_listings import (
    clean_price,
    clean_rating,
    validate_listing_ids
)


def run_pipeline():

    input_file = (
        "data/raw/london_listings_2026-12-03.csv.gz"
    )

    output_file = (
        "data/processed/london_listings_cleaned.csv"
    )

    print("SmartStay Data Transformation Pipeline")
    print("--------------------------------------")

    # Step 1: Read raw dataset
    print("Reading raw Airbnb dataset...")

    df = pd.read_csv(input_file)

    print(f"Original records: {len(df):,}")

    # Step 2: Clean price
    print("Cleaning listing prices...")

    df = clean_price(df)

    # Step 3: Validate ratings
    print("Validating listing ratings...")

    df = clean_rating(df)

    # Step 4: Validate listing IDs
    print("Validating listing IDs...")

    df = validate_listing_ids(df)

    # Step 5: Save cleaned dataset
    print("Saving cleaned dataset...")

    df.to_csv(output_file, index=False)

    print("--------------------------------------")
    print("Transformation completed!")
    print(f"Total records: {len(df):,}")
    print(f"Output file: {output_file}")


if __name__ == "__main__":
    run_pipeline()
