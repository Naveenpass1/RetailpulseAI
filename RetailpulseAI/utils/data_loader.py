"""
Module 1: Synthetic Data Simulation & Data Ingestion
Generates synthetic multi-store retail transactions with seeded intentional anomalies
matching the enterprise placement blueprint.
"""

import os
import random
from datetime import datetime, timedelta
import pandas as pd
import numpy as np

STORES = [
    "Bangalore MG Rd", 
    "Mumbai Central", 
    "Pune FC Road", 
    "Delhi CP", 
    "Kolkata Park St"
]

CATEGORIES = ["Apparel", "Electronics", "Groceries", "Home & Living"]

STORE_REGIONS = {
    "Bangalore MG Rd": "South",
    "Mumbai Central": "West",
    "Pune FC Road": "West",
    "Delhi CP": "North",
    "Kolkata Park St": "East"
}

def generate_transactions(num_weeks: int = 8, seed: int = 42) -> pd.DataFrame:
    """
    Simulate multi-store daily transaction records across categories with deterministic anomalies:
    - Bangalore MG Rd: Week 6 crash (-63.7%) & Week 7 rebound (+184%)
    - Mumbai Central: Week 8 surge (+76.7%)
    - Pune FC Road: Weeks 7–8 low-margin underperformance (-56.3% vs chain avg, 14-18% margin)
    """
    random.seed(seed)
    np.random.seed(seed)
    
    records = []
    base_date = datetime(2026, 1, 5)
    txn_counter = 1000

    for week in range(1, num_weeks + 1):
        for day in range(7):
            current_date = base_date + timedelta(weeks=week - 1, days=day)
            for store in STORES:
                for cat in CATEGORIES:
                    txn_counter += 1
                    
                    # Store-specific baseline sizing
                    store_mult = {
                        "Mumbai Central": 1.15,
                        "Bangalore MG Rd": 1.08,
                        "Delhi CP": 1.02,
                        "Kolkata Park St": 0.92,
                        "Pune FC Road": 0.88
                    }.get(store, 1.0)
                    
                    category_mult = {
                        "Electronics": 1.25,
                        "Apparel": 1.05,
                        "Groceries": 0.90,
                        "Home & Living": 0.80
                    }.get(cat, 1.0)

                    base_rev = random.uniform(85000, 145000) * store_mult * category_mult
                    margin_mult = random.uniform(0.35, 0.44)

                    # Plant intentional anomalies matching prompt specification
                    if store == "Bangalore MG Rd" and week == 6:
                        base_rev *= 0.363  # -63.7% supply shortfall drop
                    elif store == "Bangalore MG Rd" and week == 7:
                        base_rev *= 2.84   # +184% post-crash rebound
                    elif store == "Mumbai Central" and week == 8:
                        base_rev *= 1.767  # +76.7% promotional surge
                    elif store == "Pune FC Road" and week in (7, 8):
                        base_rev *= 0.437  # -56.3% underperformance
                        margin_mult = 0.16  # compressed gross margin

                    cost = base_rev * (1.0 - margin_mult)
                    unit_price = random.uniform(600, 2200)
                    units = max(1, int(base_rev / unit_price))

                    records.append({
                        "txn_id": f"TXN-{txn_counter}",
                        "date": current_date.strftime("%Y-%m-%d"),
                        "week": int(week),
                        "store": store,
                        "category": cat,
                        "revenue": round(float(base_rev), 2),
                        "cost": round(float(cost), 2),
                        "units_sold": int(units)
                    })

    df = pd.DataFrame(records)
    return df

def ensure_sample_csv(csv_path: str = "data/sample_retail_data.csv") -> pd.DataFrame:
    """Ensure sample CSV exists on disk, create if missing."""
    os.makedirs(os.path.dirname(csv_path), exist_ok=True)
    if not os.path.exists(csv_path) or os.path.getsize(csv_path) == 0:
        df = generate_transactions(8)
        df.to_csv(csv_path, index=False)
        return df
    return pd.read_csv(csv_path)
