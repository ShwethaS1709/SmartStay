
import pandas as pd

from python.validation.generate_report import generate_quality_report


def test_generate_quality_report():

    df = pd.DataFrame({
        "id": [1001, 1002, 1002, None],
        "price_numeric": [100, 0, -50, None],
        "rating_clean": [4.5, 0, 6, None],
        "accommodates": [2, 4, 0, -1]
    })

    report = generate_quality_report(df)

    assert len(report) == 7

    assert report.loc[
    report["quality_check"] == "Missing Listing IDs",
    "affected_records"
].iloc[0] == 1

    assert report.loc[
    report["quality_check"] == "Duplicate Listing IDs",
    "affected_records"
].iloc[0] == 2
    
    # Missing price warning
    assert report.loc[
        report["quality_check"] == "Missing Prices",
        "status"
    ].iloc[0] == "WARNING"

    # Missing cleaned rating warning
    assert report.loc[
        report["quality_check"] == "Missing Cleaned Ratings",
        "status"
    ].iloc[0] == "WARNING"


    print(report)
