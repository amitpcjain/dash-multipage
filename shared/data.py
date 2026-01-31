"""
Shared data fetching module for all dashboards
"""

import polars as pl
import mysql.connector
from mysql.connector import pooling
import threading
import time

# Database configuration
DB_CONFIG = {
    'host': 'localhost',
    'user': 'root',
    'password': 'abcd1234',
    'database': 'classicmodels'
}

# Create connection pool
connection_pool = pooling.MySQLConnectionPool(
    pool_name="dashboard_pool",
    pool_size=5,
    **DB_CONFIG
)

# Data sources configuration
DATA_SOURCES = {
    "unitSalesByMinute": """
        SELECT DATE_FORMAT(record_time, '%Y-%m-%d %H:%i:00') AS minute,
               SUM(number_of_units) AS totalUnitsSold
        FROM sales_data
        WHERE record_time >= DATE_FORMAT(NOW(), '%Y-%m-%d %H:00:00')
          AND record_time <= NOW()
        GROUP BY minute
        ORDER BY minute
    """,
    "demandByCategory": """
        SELECT category,
               SUM(gross_demand) AS totalGrossDemand,
               SUM(forecast_demand) AS totalForecastDemand
        FROM sales_data
        WHERE record_time >= CURDATE() AND record_time < NOW()
        GROUP BY category
    """,
    "topItems": """
        SELECT item_name,
               SUM(number_of_units) AS totalUnitsSold
        FROM sales_data
        WHERE record_time >= CURDATE() AND record_time < NOW()
        GROUP BY item_name
        ORDER BY totalUnitsSold DESC
        LIMIT 10
    """,
    "categoryDistribution": """
        SELECT category,
               SUM(gross_demand) AS totalGrossDemand
        FROM sales_data
        WHERE record_time >= CURDATE() AND record_time < NOW()
        GROUP BY category
    """
}

# Global data store
data_store = {key: pl.DataFrame() for key in DATA_SOURCES}

def execute_query(query):
    """Execute SQL query and return Polars DataFrame"""
    try:
        conn = connection_pool.get_connection()
        cursor = conn.cursor(dictionary=True)
        cursor.execute(query)
        rows = cursor.fetchall()
        cursor.close()
        conn.close()
        if not rows:
            return pl.DataFrame()
        return pl.DataFrame(rows)
    except Exception as e:
        print(f"Query error: {e}")
        return pl.DataFrame()

def data_fetcher():
    """Background thread to fetch data at intervals"""
    while True:
        for source_name, query in DATA_SOURCES.items():
            try:
                df = execute_query(query)
                data_store[source_name] = df
            except Exception as e:
                print(f"Error fetching {source_name}: {e}")
        time.sleep(1)

def start_data_fetcher():
    """Start the background data fetcher thread"""
    thread = threading.Thread(target=data_fetcher, daemon=True)
    thread.start()
    return thread

def get_data(source_name):
    """Get data from store"""
    return data_store.get(source_name, pl.DataFrame())