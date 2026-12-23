
import pandas as pd

from python.validation.quarantine import (
    identify_invalid_records,
    add_quarantine_reason
)


def sample_data():

    return pd.DataFrame({
        "id": [1001, 1002, 1002, None, 1005],
        "price_numeric": [100, 0, 150, 200, 250],
        "rating_clean": [4.5, 4.2, 5.0, 4.8, 6.0],
        "accommodates": [2, 0, 3, 2, 4]
    })


def test_identify_invalid_records():

    df = sample_data()

    invalid_records = identify_invalid_records(df)

    assert len(invalid_records) == 4


def test_add_quarantine_reason():

    df = sample_data()

    invalid_records = identify_invalid_records(df)

    quarantined = add_quarantine_reason(invalid_records)

    assert "quarantine_reason" in quarantined.columns

    assert quarantined["quarantine_reason"].notna().all()

    assert quarantined["quarantine_reason"].str.len().gt(0).all()


def test_multiple_quarantine_reasons():

    df = sample_data()

    invalid_records = identify_invalid_records(df)

    quarantined = add_quarantine_reason(invalid_records)

    duplicate_record = quarantined[
        quarantined["id"] == 1002
    ]

    assert duplicate_record["quarantine_reason"].str.contains(
        "Duplicate listing ID"
    ).all()
