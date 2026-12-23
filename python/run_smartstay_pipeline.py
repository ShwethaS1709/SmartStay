
import os
import sys
import pandas as pd

from python.transformations.clean_listings import (
    clean_price,
    clean_rating,
    validate_listing_ids
)

from python.validation.generate_report import generate_quality_report

from python.validation.quarantine import (
    identify_invalid_records,
    add_quarantine_reason
)


RAW_FILE = "data/raw/london_listings_2026-12-03.csv.gz"

CLEANED_FILE = "data/processed/london_listings_cleaned.csv"

VALID_FILE = "data/curated/london_listings_validated.csv"

QUARANTINE_FILE = "data/quarantine/invalid_listings.csv"

QUALITY_REPORT_FILE = "data/quality_reports/london_quality_report.csv"


def run_pipeline():

    print("=" * 55)
    print("SMARTSTAY - END-TO-END DATA PIPELINE")
    print("=" * 55)

    # Step 1: Load raw data
    print("\nSTEP 1: Loading raw Airbnb dataset...")

    df = pd.read_csv(RAW_FILE)

    print(f"Records loaded: {len(df):,}")

    # Step 2: Clean data
    print("\nSTEP 2: Cleaning listing data...")

    df = clean_price(df)
    df = clean_rating(df)
    df = validate_listing_ids(df)

    os.makedirs("data/processed", exist_ok=True)

    df.to_csv(CLEANED_FILE, index=False)

    print(f"Cleaned dataset saved: {CLEANED_FILE}")

    # Step 3: Run quality checks
    print("\nSTEP 3: Running data quality checks...")

    report = generate_quality_report(df)

    print("\nDATA QUALITY REPORT")
    print(report.to_string(index=False))

    os.makedirs("data/quality_reports", exist_ok=True)

    report.to_csv(QUALITY_REPORT_FILE, index=False)

    print(f"\nQuality report saved: {QUALITY_REPORT_FILE}")

    # Step 4: Identify invalid records
    print("\nSTEP 4: Separating valid and invalid records...")

    invalid_records = identify_invalid_records(df)

    quarantined = add_quarantine_reason(invalid_records)

    valid_records = df.drop(index=invalid_records.index).copy()

    os.makedirs("data/quarantine", exist_ok=True)
    os.makedirs("data/curated", exist_ok=True)

    quarantined.to_csv(QUARANTINE_FILE, index=False)
    valid_records.to_csv(VALID_FILE, index=False)

    print(f"Valid records: {len(valid_records):,}")
    print(f"Quarantined records: {len(quarantined):,}")

    # Step 5: Check critical failures
    print("\nSTEP 5: Checking critical validation results...")

    critical_failures = report[
        (report["severity"] == "ERROR")
        & (report["status"] == "FAIL")
    ]

    if not critical_failures.empty:

        print("\nCRITICAL DATA QUALITY FAILURES DETECTED")

        print(critical_failures.to_string(index=False))

        print("\nPipeline stopped before downstream processing.")

        return False

    print("\nAll critical quality checks passed!")

    print("\n" + "=" * 55)
    print("SMARTSTAY PIPELINE COMPLETED SUCCESSFULLY")
    print("=" * 55)

    return True


if __name__ == "__main__":

    try:
        success = run_pipeline()

        if not success:
            sys.exit(1)

    except Exception as error:

        print(f"\nPIPELINE FAILED: {error}")

        sys.exit(1)
