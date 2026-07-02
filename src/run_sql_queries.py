import sqlite3
import pandas as pd

# Connect database
connection = sqlite3.connect("../database/sales.db")

# Run SQL query
query = """
SELECT 
    category,
    SUM(sales) AS total_sales,
    SUM(profit) AS total_profit
FROM sales
GROUP BY category
ORDER BY total_sales DESC;
"""

result = pd.read_sql_query(query, connection)

print(result)

connection.close()