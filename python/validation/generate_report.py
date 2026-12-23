
import pandas as pd

from python.validation.quality_checks import (
    check_missing_ids,
    check_duplicate_ids,
    check_invalid_prices,
    check_invalid_ratings,
    check_invalid_accommodates,
    check_missing_prices,
    check_missing_ratings
)


def generate_quality_report(df: pd.DataFrame) -> pd.DataFrame:
    """
    Generate a data quality report with severity levels.
    """

    checks = [
        {
            "quality_check": "Missing Listing IDs",
            "affected_records": check_missing_ids(df),
            "severity": "ERROR"
        },
        {
            "quality_check": "Duplicate Listing IDs",
            "affected_records": check_duplicate_ids(df),
            "severity": "ERROR"
        },
        {
            "quality_check": "Invalid Prices",
            "affected_records": check_invalid_prices(df),
            "severity": "ERROR"
        },
        {
            "quality_check": "Invalid Ratings",
            "affected_records": check_invalid_ratings(df),
            "severity": "ERROR"
        },
        {
            "quality_check": "Invalid Accommodates",
            "affected_records": check_invalid_accommodates(df),
            "severity": "ERROR"
        },
        {
            "quality_check": "Missing Prices",
            "affected_records": check_missing_prices(df),
            "severity": "WARNING"
        },
        {
            "quality_check": "Missing Cleaned Ratings",
            "affected_records": check_missing_ratings(df),
            "severity": "WARNING"
        }
    ]

    for check in checks:
        count = check["affected_records"]

        if count == 0:
            check["status"] = "PASS"
        elif check["severity"] == "WARNING":
            check["status"] = "WARNING"
        else:
            check["status"] = "FAIL"

    return pd.DataFrame(checks)
