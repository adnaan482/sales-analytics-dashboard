import pandas as pd
import sqlite3


def load_and_preprocess_data(filepath=None):

    # Connect to SQLite database
    connection = sqlite3.connect("database/sales.db")

    # Load data from SQL table
    df = pd.read_sql_query(
        "SELECT * FROM sales",
        connection
    )

    connection.close()


    # Parse dates
    df['Order Date'] = pd.to_datetime(df['Order Date'])
    df['Ship Date'] = pd.to_datetime(df['Ship Date'])


    # Sort by Order Date
    df = df.sort_values('Order Date').reset_index(drop=True)


    # Date Features
    df['Order Year'] = df['Order Date'].dt.year
    df['Order Month'] = df['Order Date'].dt.month
    df['Order YearMonth'] = df['Order Date'].dt.to_period('M')
    df['Order DayOfWeek'] = df['Order Date'].dt.day_name()
    df['Order Quarter'] = df['Order Date'].dt.to_period('Q')


    # Financial Features
    df['Cost'] = round(df['Sales'] - df['Profit'], 2)

    df['Profit Margin (%)'] = round(
        (df['Profit'] / df['Sales']) * 100,
        2
    )

    df['Unit Price'] = round(
        df['Sales'] / df['Quantity'] / (1 - df['Discount']),
        2
    )


    return df



def get_kpi_summary(df):

    total_sales = df['Sales'].sum()
    total_profit = df['Profit'].sum()
    total_quantity = df['Quantity'].sum()

    avg_margin = (
        (total_profit / total_sales) * 100
        if total_sales > 0 else 0
    )

    avg_order_value = df.groupby('Order ID')['Sales'].sum().mean()


    return {
        "Total Sales": total_sales,
        "Total Profit": total_profit,
        "Total Quantity": total_quantity,
        "Profit Margin (%)": avg_margin,
        "Avg Order Value": avg_order_value
    }