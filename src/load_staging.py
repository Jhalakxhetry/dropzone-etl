import shutil
from pathlib import Path

import pandas as pd

from db import get_connection 

INCOMING = Path("dropzone/incoming")
PROCESSED = Path("dropzone/processed")
FAILED = Path("dropzone/failed")

REQUIRED = [
    "order_id", "order_date", "customer_name", "customer_city",
    "product_name", "category", "quantity", "unit_price",
]

INSERT = (
    "INSERT INTO stg_sales (source_file, "+", ".join(REQUIRED)+")"
    "VALUES ("+",".join(["%s"]*(len(REQUIRED)+1))+")"
)

def validate(df):
    missing = [c for c in REQUIRED if c not in df.columns]
    if missing:
        raise ValueError(f"Missing columns: {missing}")
    df = df[REQUIRED].copy()
    if df.isnull().any().any():
        raise ValueError("Empty values found")
    df["order_id"] = pd.to_numeric(df["order_id"]).astype(int)
    df["order_date"] = pd.to_datetime(df["order_date"]).dt.date
    df["quantity"] = pd.to_numeric(df["quantity"]).astype(int)
    df["unit_price"] = pd.to_numeric(df["unit_price"])
    if (df["quantity"] <= 0).any() or (df["unit_price"]<0).any():
        raise ValueError("Bad quantity or price")
    return df

def load_file(path):
    df = validate(pd.read_csv(path))
    rows = [(path.name, *r) for r in df.itertuples(index=False, name= None)]
    with get_connection() as conn:
        with conn.cursor() as cur:
            cur.executemany(INSERT, rows)
    return len(rows)

def main():
    PROCESSED.mkdir(parents = True, exist_ok=True)
    FAILED.mkdir(parents=True, exist_ok=True)
    files = sorted (INCOMING.glob("*.csv"))
    if not files:
        print("No files to process.")
    for path in files:
        try:
            count = load_file(path)
            shutil.move(str(path), PROCESSED / path.name)
            print(f"0K: {path.name}({count} rows)")
        except Exception as e:
            shutil.move(str(path), FAILED /path.name)
            print(f"FAILED: {path.name} - {e}")
if __name__ == "__main__":
    main()


        
