from db import get_connection

STEPS = [
    ("customers", """
        INSERT INTO dim_customer (customer_name, customer_city)
        SELECT DISTINCT customer_name, customer_city FROM stg_sales
        ON CONFLICT (customer_name, customer_city) DO NOTHING
    """),
    ("products", """
        INSERT INTO dim_product (product_name, category)
        SELECT DISTINCT product_name, category FROM stg_sales
        ON CONFLICT (product_name) DO NOTHING
    """),
    ("dates", """
        INSERT INTO dim_date (date_key, full_date, year, month, day, day_name)
        SELECT DISTINCT
            to_char(order_date, 'YYYYMMDD')::int,
            order_date,
            EXTRACT(YEAR FROM order_date)::int,
            EXTRACT(MONTH FROM order_date)::int,
            EXTRACT(DAY FROM order_date)::int,
            trim(to_char(order_date, 'Day'))
        FROM stg_sales
        ON CONFLICT (date_key) DO NOTHING
    """),
    ("sales", """
        INSERT INTO fact_sales
            (order_id, date_key, customer_key, product_key,
             quantity, unit_price, total_amount)
        SELECT
            s.order_id,
            to_char(s.order_date, 'YYYYMMDD')::int,
            c.customer_key,
            p.product_key,
            s.quantity,
            s.unit_price,
            s.quantity * s.unit_price
        FROM stg_sales s
        JOIN dim_customer c
            ON c.customer_name = s.customer_name
            AND c.customer_city = s.customer_city
        JOIN dim_product p ON p.product_name = s.product_name
        ON CONFLICT (order_id) DO NOTHING
    """),
]

with get_connection() as conn:
    for name, sql in STEPS:
        cur = conn.execute(sql)
        print(f"{name}: {cur.rowcount} new rows")