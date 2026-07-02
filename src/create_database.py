import pandas as pd
import sqlite3

# Load CSV file
df = pd.read_csv("../data/raw/sales_data.csv")

# Create database connection
connection = sqlite3.connect("../database/sales.db")

# Store data into SQL table
df.to_sql("sales", connection, if_exists="replace", index=False)

print("Database created successfully!")

connection.close()