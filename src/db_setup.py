import os
import sqlite3
import pandas as pd

def setup_database():
    csv_path = os.path.join("data", "raw", "sales_data.csv")
    db_path = os.path.join("data", "sales.db")
    
    # Step 1: Verify source CSV exists
    if not os.path.exists(csv_path):
        raise FileNotFoundError(f"Source CSV file not found at {csv_path}. Please run generate_data.py first.")
        
    print(f"1. Reading CSV file from: {csv_path}")
    # Read the data using pandas
    df = pd.read_csv(csv_path)
    
    # Step 2: Establish connection to SQLite (creates sales.db if it doesn't exist)
    print(f"2. Creating/connecting to SQLite database: {db_path}")
    conn = sqlite3.connect(db_path)
    cursor = conn.cursor()
    
    # Step 3: Create the sales table
    print("3. Dropping existing table and creating a new 'sales' table...")
    cursor.execute("DROP TABLE IF EXISTS sales;")
    
    # Define SQLite types: SQLite supports NULL, INTEGER, REAL, TEXT, and BLOB.
    cursor.execute("""
        CREATE TABLE sales (
            order_id TEXT,
            order_date TEXT,
            ship_date TEXT,
            ship_mode TEXT,
            customer_id TEXT,
            customer_name TEXT,
            segment TEXT,
            region TEXT,
            state TEXT,
            city TEXT,
            product_id TEXT,
            category TEXT,
            sub_category TEXT,
            product_name TEXT,
            sales REAL,
            quantity INTEGER,
            discount REAL,
            profit REAL
        );
    """)
    
    # Step 4: Insert the CSV data into the table
    print("4. Inserting data into 'sales' table...")
    # Use pandas to_sql for fast bulk insertion
    df.to_sql('sales', conn, if_exists='append', index=False)
    
    # Commit changes
    conn.commit()
    
    # Verification check
    cursor.execute("SELECT COUNT(*) FROM sales;")
    inserted_rows = cursor.fetchone()[0]
    print(f"5. Verification: Database setup complete! Successfully loaded {inserted_rows} rows.")
    
    # Close connection
    conn.close()

if __name__ == "__main__":
    setup_database()
