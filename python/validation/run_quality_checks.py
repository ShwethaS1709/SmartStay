
import pandas as pd

from python.validation.generate_report import generate_quality_report


def main():

    input_file = "data/processed/london_listings_cleaned.csv"
    output_file = "data/quality_reports/london_quality_report.csv"

    print("SmartStay Data Quality Framework")
    print("--------------------------------")

    print("Loading processed Airbnb dataset...")

    df = pd.read_csv(input_file)

    print(f"Records loaded: {len(df):,}")

    print("\nRunning data quality checks...")

    report = generate_quality_report(df)

    print("\nDATA QUALITY REPORT")
    print(report.to_string(index=False))

    print("\nSaving quality report...")

    import os
    os.makedirs("data/quality_reports", exist_ok=True)

    report.to_csv(output_file, index=False)

    print(f"\nReport saved: {output_file}")
    print("\nQuality checks completed!")


if __name__ == "__main__":
    main()
