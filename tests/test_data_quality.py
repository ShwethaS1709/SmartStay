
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


def test_check_missing_ids():
    df = pd.DataFrame({
        "id": [1001, 1002, None, 1004]
    })

    assert check_missing_ids(df) == 1


def test_check_duplicate_ids():
    df = pd.DataFrame({
        "id": [1001, 1002, 1002, 1004]
    })

    assert check_duplicate_ids(df) == 2


def test_check_invalid_prices():
    df = pd.DataFrame({
        "price_numeric": [100, 0, -50, None, 250]
    })

    assert check_invalid_prices(df) == 2


def test_check_invalid_ratings():
    df = pd.DataFrame({
        "rating_clean": [4.5, 1, 5, 0, 6, None]
    })

    assert check_invalid_ratings(df) == 2


def test_check_invalid_accommodates():
    df = pd.DataFrame({
        "accommodates": [2, 4, 0, -1, None]
    })

    assert check_invalid_accommodates(df) == 2

def test_check_missing_prices():
    df = pd.DataFrame({
        "price_numeric": [100, None, 50, None]
    })

    assert check_missing_prices(df) == 2


def test_check_missing_ratings():
    df = pd.DataFrame({
        "rating_clean": [4.5, None, 5, None]
    })

    assert check_missing_ratings(df) == 2