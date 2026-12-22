create table if not exists stg_sales (
    id serial primary key,
    source_file text not null,
    order_id int,
    order_date date,
    customer_name text,
    customer_city text,
    product_name text,
    category text,
    quantity int,
    unit_price numeric(10,2),
    loaded_at timestamptz default now()
);

create table if not exists dim_customer(
    customer_key Serial primary key,
    customer_name text not null,
    customer_city text not null,
    unique (customer_name, customer_city)
);

create table if not exists dim_product(
    product_key serial primary key,
    product_name text not null unique,
    category text not null
);

create table if not exists dim_date(
    date_key int primary key,
    full_date date not null unique,
    year int not null,
    month int not null,
    day int not null,
    day_name text not null
);

create table if not exists fact_sales(
    sale_key serial primary key,
    order_id int not null unique,
    date_key int not null references dim_date (date_key),
    customer_key int not null references dim_customer (customer_key),
    product_key int not null references dim_product (product_key),
    quantity int not null,
    unit_price numeric(10,2) not null,
    total_amount numeric(12,2) not null
);

