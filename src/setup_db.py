from pathlib import Path

from db import get_connection

sql= Path("sql/schema.sql").read_text()

with get_connection() as conn:
    conn.execute(sql)

print("Tables ready!")

