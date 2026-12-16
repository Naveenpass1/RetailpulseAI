"""
Database Integration: SQLite Persistent Layer (src/db.py)
Models an enterprise data warehouse environment where transactions are stored
relationally rather than as flat files.
"""

import sqlite3
import os
import pandas as pd
from typing import Optional, Dict, Any

DB_PATH = "retailpulse.db"

def get_connection(db_path: str = DB_PATH) -> sqlite3.Connection:
    """Create and return a database connection."""
    conn = sqlite3.connect(db_path, check_same_thread=False)
    conn.row_factory = sqlite3.Row
    return conn

def init_db(db_path: str = DB_PATH) -> None:
    """Initialize SQLite database with the enterprise transactions table schema."""
    conn = get_connection(db_path)
    cur = conn.cursor()
    cur.execute("""
    CREATE TABLE IF NOT EXISTS transactions (
        txn_id TEXT PRIMARY KEY,
        date TEXT,
        week INTEGER,
        store TEXT,
        category TEXT,
        revenue REAL,
        cost REAL,
        units_sold INTEGER
    )
    """)
    conn.commit()
    conn.close()

def insert_transactions(df: pd.DataFrame, db_path: str = DB_PATH, if_exists: str = "append") -> int:
    """
    Insert transactions into the SQLite database table.
    Returns the number of rows inserted.
    """
    init_db(db_path)
    conn = get_connection(db_path)
    df = df.copy()

    # Map common alternate column names (e.g. retail_sales_transactions.csv)
    column_aliases = {
        "transaction_id": "txn_id",
        "transaction_date": "date",
        "store_name": "store",
        "revenue_inr": "revenue",
        "total_cost_inr": "cost",
        "quantity": "units_sold",
    }
    rename_map = {
        src: dst for src, dst in column_aliases.items()
        if src in df.columns and dst not in df.columns
    }
    if rename_map:
        df = df.rename(columns=rename_map)

    if "week" in df.columns and not pd.api.types.is_numeric_dtype(df["week"]):
        extracted = df["week"].astype(str).str.extract(r"(\d+)", expand=False)
        if extracted.notna().all():
            df["week"] = extracted.astype(int)

    # Ensure correct columns exist
    expected_cols = ["txn_id", "date", "week", "store", "category", "revenue", "cost", "units_sold"]
    for col in expected_cols:
        if col not in df.columns:
            if col == "txn_id":
                df["txn_id"] = [f"TXN-{1000 + i}" for i in range(len(df))]
            elif col == "week" and "date" in df.columns:
                df["week"] = pd.to_datetime(df["date"]).dt.isocalendar().week
            elif col == "units_sold":
                df["units_sold"] = (df["revenue"] / 1000).fillna(1).astype(int)
    
    clean_df = df[expected_cols].copy()
    
    if if_exists == "replace":
        clean_df.to_sql("transactions", conn, if_exists="replace", index=False)
    else:
        # Use insert or ignore to avoid primary key collisions on repeated loads
        clean_df.to_sql("transactions_temp", conn, if_exists="replace", index=False)
        cur = conn.cursor()
        cur.execute("""
        INSERT OR REPLACE INTO transactions (txn_id, date, week, store, category, revenue, cost, units_sold)
        SELECT txn_id, date, week, store, category, revenue, cost, units_sold FROM transactions_temp
        """)
        cur.execute("DROP TABLE IF EXISTS transactions_temp")
        conn.commit()
        
    conn.close()
    return len(clean_df)

def query_transactions(db_path: str = DB_PATH) -> pd.DataFrame:
    """Query all transaction records ordered by week and date."""
    init_db(db_path)
    conn = get_connection(db_path)
    try:
        df = pd.read_sql_query("SELECT * FROM transactions ORDER BY week ASC, date ASC", conn)
    except Exception:
        df = pd.DataFrame()
    finally:
        conn.close()
    return df

def execute_custom_sql(sql_query: str, db_path: str = DB_PATH) -> pd.DataFrame:
    """Execute arbitrary SQL query for the interactive Warehouse Inspector."""
    init_db(db_path)
    conn = get_connection(db_path)
    try:
        df = pd.read_sql_query(sql_query, conn)
    finally:
        conn.close()
    return df

def get_db_metrics(db_path: str = DB_PATH) -> Dict[str, Any]:
    """Return database telemetry stats: row count, total revenue, stores, weeks."""
    init_db(db_path)
    conn = get_connection(db_path)
    cur = conn.cursor()
    
    stats = {
        "row_count": 0,
        "total_revenue": 0.0,
        "stores_count": 0,
        "weeks_count": 0,
        "db_size_kb": 0.0
    }
    
    try:
        cur.execute("SELECT COUNT(*), COALESCE(SUM(revenue), 0), COUNT(DISTINCT store), COUNT(DISTINCT week) FROM transactions")
        row = cur.fetchone()
        if row:
            stats["row_count"] = row[0]
            stats["total_revenue"] = row[1]
            stats["stores_count"] = row[2]
            stats["weeks_count"] = row[3]
            
        if os.path.exists(db_path):
            stats["db_size_kb"] = round(os.path.getsize(db_path) / 1024, 2)
    except Exception:
        pass
    finally:
        conn.close()
        
    return stats
