
import pandas as pd


def clean_price(df: pd.DataFrame) -> pd.DataFrame:
    """
    Convert listing prices from currency-formatted strings
    into numeric values.

    Missing prices remain null.
    The original price column is preserved.
    """

    cleaned_df = df.copy()

    cleaned_df["price_numeric"] = pd.to_numeric(
        cleaned_df["price"]
        .astype("string")
        .str.replace(r"[$,]", "", regex=True),
        errors="coerce"
    )

    return cleaned_df

def clean_rating(df: pd.DataFrame) -> pd.DataFrame:
    """
    Validate listing ratings.

    Valid ratings must be between 1 and 5.
    Invalid ratings are converted to null.
    The original rating column is preserved.
    """

    cleaned_df = df.copy()

    rating = pd.to_numeric(
        cleaned_df["review_scores_rating"],
        errors="coerce"
    )

    cleaned_df["rating_clean"] = rating.where(
        rating.between(1, 5)
    )

    return cleaned_df

def validate_listing_ids(df: pd.DataFrame) -> pd.DataFrame:
    """
    Identify listings with missing or duplicate IDs.

    The original DataFrame is preserved.
    """

    validated_df = df.copy()

    validated_df["listing_id_missing"] = (
        validated_df["id"].isna()
    )

    validated_df["listing_id_duplicate"] = (
        validated_df["id"].duplicated(keep=False)
    )

    return validated_df