
import pandas as pd


def identify_invalid_records(df: pd.DataFrame) -> pd.DataFrame:
    """
    Identify records that violate critical data quality rules.
    """

    duplicate_ids = df["id"].duplicated(keep=False)

    invalid_mask = (
        df["id"].isna()
        | duplicate_ids
        | (
            df["price_numeric"].notna()
            & (df["price_numeric"] <= 0)
        )
        | (
            df["rating_clean"].notna()
            & ~df["rating_clean"].between(1, 5)
        )
        | (
            df["accommodates"].notna()
            & (df["accommodates"] <= 0)
        )
    )

    return df.loc[invalid_mask].copy()


def add_quarantine_reason(df: pd.DataFrame) -> pd.DataFrame:
    """
    Add one or more reasons explaining why each record
    was quarantined.
    """

    quarantined_df = df.copy()

    duplicate_ids = quarantined_df["id"].duplicated(keep=False)

    missing_ids = quarantined_df["id"].isna()

    invalid_prices = (
        quarantined_df["price_numeric"].notna()
        & (quarantined_df["price_numeric"] <= 0)
    )

    invalid_ratings = (
        quarantined_df["rating_clean"].notna()
        & ~quarantined_df["rating_clean"].between(1, 5)
    )

    invalid_accommodates = (
        quarantined_df["accommodates"].notna()
        & (quarantined_df["accommodates"] <= 0)
    )

    reasons = []

    for missing_id, duplicate_id, invalid_price, invalid_rating, invalid_accommodates in zip(
        missing_ids,
        duplicate_ids,
        invalid_prices,
        invalid_ratings,
        invalid_accommodates
    ):
        record_reasons = []

        if missing_id:
            record_reasons.append("Missing listing ID")

        if duplicate_id:
            record_reasons.append("Duplicate listing ID")

        if invalid_price:
            record_reasons.append("Invalid price")

        if invalid_rating:
            record_reasons.append("Invalid rating")

        if invalid_accommodates:
            record_reasons.append("Invalid accommodates")

        reasons.append("; ".join(record_reasons))

    quarantined_df["quarantine_reason"] = reasons

    return quarantined_df
