# SQL Analytics Documentation 🗄️

This directory contains the SQL code to set up a database schema and run analytics queries on the retail sales dataset. Adding SQL queries to a data science project demonstrates your ability to pull, aggregate, and analyze data directly from a relational database—a core skill requested in almost every data role.

---

## Files in this Directory
1. [schema_setup.sql](file:///c:/Users/Syed%20Mashood%20adnaan/OneDrive/Desktop/project/sql/schema_setup.sql): Defines the table schema (`sales_transactions`) to hold transaction records and gives CSV import instructions.
2. [analysis_queries.sql](file:///c:/Users/Syed%20Mashood%20adnaan/OneDrive/Desktop/project/sql/analysis_queries.sql): The SQL queries that extract key business insights.

---

## Query Explanations

### 1. Total Sales Query
* **What it does**: Computes the sum of all transaction totals in the database.
* **SQL Functions Used**:
  - `SUM(sales)`: Adds up the values in the `sales` column.
  - `ROUND(..., 2)`: Truncates decimal outputs to 2 decimal places (dollars and cents).
* **Business Context**: Shows the gross sales or top-line revenue of the company. It serves as the baseline to understand organizational scale.

### 2. Total Profit & Margins Query
* **What it does**: Calculates the total net profit and the overall profit margin percentage.
* **SQL Functions Used**:
  - `SUM(profit)`: Sums all profit values.
  - `SUM(profit) / SUM(sales) * 100`: Divides total profits by total sales to get the ratio of revenue kept as profit.
* **Business Context**: Gross sales are meaningless if you are losing money. Profit Margin shows the financial efficiency of the company (how much of every dollar earned is kept).

### 3. Top Products Query
* **What it does**: Aggregates sales and quantity sold grouped by product names, listing the top 10 products by revenue.
* **SQL Functions Used**:
  - `GROUP BY product_name, category, sub_category`: Groups transaction rows by product fields to aggregate them.
  - `AVG(discount)`: Calculates the average discount offered for that product.
  - `ORDER BY total_sales DESC`: Sorts output so the highest earning items are listed first.
  - `LIMIT 10`: Only shows the top 10 items.
* **Business Context**: Highlights your best-sellers. It also checks if high sales are driven by high discounts (which can hurt overall profits).

### 4. Monthly Sales Trend Query
* **What it does**: Aggregates sales, profit, and order count by Year and Month to track growth trajectory.
* **SQL Functions Used**:
  - `EXTRACT(YEAR FROM order_date)` & `EXTRACT(MONTH FROM order_date)`: Pulls year and month integers from date objects (ANSI SQL standard).
  - `COUNT(DISTINCT order_id)`: Counts unique Order IDs (since a single order can have multiple product items/rows, this avoids double counting orders).
* **Business Context**: Tracks performance over time to identify seasonal spikes (holiday sales) and calculate Year-over-Year (YoY) growth trends.

### 5. Region Performance Query
* **What it does**: Groups metrics by geographical regions to identify high-performing territories.
* **SQL Functions Used**:
  - `GROUP BY region`: Splits transactions into regional chunks (East, West, Central, South).
* **Business Context**: Identifies geographical areas that underperform or yield low-profit margins. Helps make strategic supply chain or marketing decisions.

### 6. Customer Analysis Query
* **What it does**: Part A analyzes core customer segments (Consumer, Corporate, Home Office). Part B lists the top 10 highest-value customers.
* **SQL Functions Used**:
  - `COUNT(DISTINCT customer_id)`: Counts unique customer profiles.
  - `COUNT(DISTINCT order_id)`: Calculates how many orders each segment/customer made (frequency).
* **Business Context**: 
  - **Part A** shows which customer segment generates the bulk of revenue and who has the highest Average Order Value.
  - **Part B** identifies "VIP" customers (Customer Lifetime Value) who drive the most revenue. Useful for customer loyalty programs.
