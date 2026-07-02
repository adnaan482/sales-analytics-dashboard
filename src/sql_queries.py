import sqlite3
import pandas as pd


def run_query(query):

    connection = sqlite3.connect("database/sales.db")

    result = pd.read_sql_query(
        query,
        connection
    )

    connection.close()

    return result



def category_sales():

    query = """
    SELECT
        Category,
        SUM(Sales) AS Total_Sales
    FROM sales
    GROUP BY Category;
    """

    return run_query(query)



def region_sales():

    query = """
    SELECT
        Region,
        SUM(Sales) AS Total_Sales
    FROM sales
    GROUP BY Region;
    """

    return run_query(query)



def top_products():

    query = """
    SELECT
        *
    FROM sales
    LIMIT 5;
    """

    return run_query(query)



def monthly_sales():

    query = """
    SELECT
        strftime('%Y-%m', "Order Date") AS Month,
        SUM(Sales) AS Monthly_Sales
    FROM sales
    GROUP BY Month
    ORDER BY Month;
    """

    return run_query(query)