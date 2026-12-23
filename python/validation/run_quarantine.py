
import os
import pandas as pd

from python.validation.quarantine import (
    identify_invalid_records,
    add_quarantine_reason
)


def main():

    input_file = "data/processed/london_listings_cleaned.csv"
    output_file = "data/quarantine/invalid_listings.csv"

    print("SmartStay Quarantine Processing")
    print("--------------------------------")

    print("Loading processed dataset...")

    df = pd.read_csv(input_file)

    print(f"Total records: {len(df):,}")

    print("\nIdentifying invalid records...")

    invalid_records = identify_invalid_records(df)

    quarantined = add_quarantine_reason(invalid_records)

    valid_records = df.drop(index=invalid_records.index)

    print(f"\nValid records: {len(valid_records):,}")
    print(f"Quarantined records: {len(quarantined):,}")

    os.makedirs("data/quarantine", exist_ok=True)

    quarantined.to_csv(output_file, index=False)

    print(f"\nQuarantine file saved: {output_file}")
    print("\nQuarantine processing completed!")


if __name__ == "__main__":
    main()
