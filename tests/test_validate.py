import sys
from pathlib import Path

import pandas as pd
import pytest

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "src"))

from load_staging import validate


def good_df():
    return pd.DataFrame([{
        "order_id": 1,
        "order_date": "2026-01-03",
        "customer_name": "Asha Rai",
        "customer_city": "Kathmandu",
        "product_name": "Notebook",
        "category": "Stationery",
        "quantity": 2,
        "unit_price": 50.0,
    }])


def test_good_data_passes():
    df = validate(good_df())
    assert len(df) == 1
    assert df.loc[0, "quantity"] == 2


def test_missing_column_rejected():
    with pytest.raises(ValueError):
        validate(good_df().drop(columns=["unit_price"]))


def test_empty_value_rejected():
    df = good_df()
    df.loc[0, "customer_city"] = None
    with pytest.raises(ValueError):
        validate(df)


def test_negative_price_rejected():
    df = good_df()
    df["unit_price"] = -5
    with pytest.raises(ValueError):
        validate(df)


def test_zero_quantity_rejected():
    df = good_df()
    df["quantity"] = 0
    with pytest.raises(ValueError):
        validate(df)
