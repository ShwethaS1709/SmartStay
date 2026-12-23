
import pandas as pd

from python.transformations.clean_listings import clean_price

from python.transformations.clean_listings import (
    clean_price,
    clean_rating,
    validate_listing_ids
)

from python.transformations.clean_listings import clean_price, clean_rating
def test_clean_price():
    data = pd.DataFrame({
        "price": ["$348.00", "$1,068.80", "$55.00", None]
    })

    result = clean_price(data)

    assert result["price_numeric"].iloc[0] == 348.00
    assert result["price_numeric"].iloc[1] == 1068.80
    assert result["price_numeric"].iloc[2] == 55.00
    assert pd.isna(result["price_numeric"].iloc[3])

    # Original column must remain unchanged
    assert data["price"].iloc[0] == "$348.00"

    print("Price cleaning test passed!")


def test_clean_rating():
    data = pd.DataFrame({
        "review_scores_rating": [
            4.85,
            5.0,
            0.0,
            -1.0,
            5.5,
            None
        ]
    })

    result = clean_rating(data)

    assert result["rating_clean"].iloc[0] == 4.85
    assert result["rating_clean"].iloc[1] == 5.0

    assert pd.isna(result["rating_clean"].iloc[2])
    assert pd.isna(result["rating_clean"].iloc[3])
    assert pd.isna(result["rating_clean"].iloc[4])
    assert pd.isna(result["rating_clean"].iloc[5])

    # Original rating column must remain unchanged
    assert data["review_scores_rating"].iloc[2] == 0.0

    print("Rating cleaning test passed!")


def test_validate_listing_ids():
    data = pd.DataFrame({
        "id": [1001, 1002, 1003, 1002, None]
    })

    result = validate_listing_ids(data)

    # Unique listing ID
    assert result["listing_id_duplicate"].iloc[0] == False

    # Both occurrences of duplicate ID 1002
    assert result["listing_id_duplicate"].iloc[1] == True
    assert result["listing_id_duplicate"].iloc[3] == True

    # Missing ID
    assert result["listing_id_missing"].iloc[4] == True

    # Original data remains unchanged
    assert data["id"].iloc[1] == 1002

    print("Listing ID validation test passed!")


if __name__ == "__main__":
    test_clean_price()
