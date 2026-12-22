# Dropzone ETL with a Star Schema
Watch me build it live: [Youtube video] (https://youtube.com/playlist?list=PLF1T84QlrSiE&si=9Ch22znNunmBksuv)

A small ETL pipeline. CSV sales files are dropped into a folder, validated, loaded into PostgreSQL staging, and modeled into a star schema (one fact table and three dimension tables).

Built live on YouTube as a learning project, with an AI assistant as a guide. I wrote, ran and debugged the code myself.

## How it works

1. Drop a CSV into `dropzone/incoming`
2. `load_staging.py` validates it (required columns, no empty values, positive quantity and price) and loads it into `stg_sales`
3. Good files move to `dropzone/processed`, bad files move to `dropzone/failed` with the reason printed
4. `build_star.py` fills `dim_customer`, `dim_product`, `dim_date` and `fact_sales`
5. Re-running is safe: duplicates are skipped

## Star schema

- `fact_sales`: one row per sale (quantity, unit price, total amount)
- `dim_customer`, `dim_product`, `dim_date`: who, what, when

## Tech

Python, pandas, PostgreSQL, psycopg, pytest

## Run it

```
python -m venv venv
venv\Scripts\activate
pip install -r requirements.txt
```

1. Copy `.env.example` to `.env` and fill in your own database settings
2. Create a database called `dropzone_db`
3. `python src/setup_db.py` creates the tables
4. Copy a file from `sample_data` into `dropzone/incoming`
5. `python run_etl.py` runs the whole pipeline
6. `python -m pytest` runs the tests
