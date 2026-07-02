-- Database Table Schema definition for Sales Analytics Project
-- This script creates the table structure to hold our CSV transaction records.
-- Compatible with PostgreSQL, SQLite, MySQL, and Snowflake.

CREATE TABLE sales_transactions (
    order_id VARCHAR(50),
    order_date DATE,
    ship_date DATE,
    ship_mode VARCHAR(50),
    customer_id VARCHAR(50),
    customer_name VARCHAR(100),
    segment VARCHAR(50),
    region VARCHAR(50),
    state VARCHAR(50),
    city VARCHAR(50),
    product_id VARCHAR(50),
    category VARCHAR(50),
    sub_category VARCHAR(50),
    product_name VARCHAR(255),
    sales DECIMAL(10, 2),
    quantity INT,
    discount DECIMAL(4, 2),
    profit DECIMAL(10, 2)
);

-- How to import data:
-- PostgreSQL: COPY sales_transactions FROM '/path/to/sales_data.csv' DELIMITER ',' CSV HEADER;
-- SQLite: .mode csv | .import sales_data.csv sales_transactions
