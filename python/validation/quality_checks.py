
import pandas as pd


def check_missing_ids(df: pd.DataFrame) -> int:
    """Count listings with missing IDs."""
    return int(df["id"].isna().sum())


def check_duplicate_ids(df: pd.DataFrame) -> int:
    """Count all records involved in duplicate listing IDs."""
    return int(df["id"].duplicated(keep=False).sum())


def check_invalid_prices(df: pd.DataFrame) -> int:
    """Count non-null prices that are zero or negative."""
    return int(
        (df["price_numeric"].notna() &
         (df["price_numeric"] <= 0)).sum()
    )


def check_invalid_ratings(df: pd.DataFrame) -> int:
    """Count non-null ratings outside the 1–5 range."""
    return int(
        (df["rating_clean"].notna() &
         ~df["rating_clean"].between(1, 5)).sum()
    )


def check_invalid_accommodates(df: pd.DataFrame) -> int:
    """Count non-null accommodation values that are zero or negative."""
    return int(
        (df["accommodates"].notna() &
         (df["accommodates"] <= 0)).sum()
    )

def check_missing_prices(df: pd.DataFrame) -> int:
    """Count listings with missing prices."""
    return int(df["price_numeric"].isna().sum())


def check_missing_ratings(df: pd.DataFrame) -> int:
    """Count listings with missing cleaned ratings."""
    return int(df["rating_clean"].isna().sum())
