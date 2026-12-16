"""
Module: Power BI Relational Star Schema Exporter
Exports dimension and fact tables for Power BI Desktop star-schema modeling,
complete with DAX measure references.
"""

import io
import zipfile
import pandas as pd
from typing import Dict, Any, Tuple

DAX_SNIPPETS = """// ==========================================
// RETAILPULSE AI - POWER BI DAX MEASURES
// ==========================================

Total Revenue = 
SUM(fact_weekly_kpis[revenue])

Total Cost = 
SUM(fact_weekly_kpis[cost])

Gross Profit = 
[Total Revenue] - [Total Cost]

Profit Margin % = 
DIVIDE(
    [Total Revenue] - [Total Cost],
    [Total Revenue],
    0
) * 100

WoW Growth % = 
VAR CurrentWeek = MAX(fact_weekly_kpis[week])
VAR CurrentRev = [Total Revenue]
VAR PriorRev = 
    CALCULATE(
        [Total Revenue],
        FILTER(ALL(fact_weekly_kpis[week]), fact_weekly_kpis[week] = CurrentWeek - 1)
    )
RETURN
    DIVIDE(CurrentRev - PriorRev, PriorRev, 0) * 100

Active Anomalies Count = 
COUNTROWS(fact_anomalies)

// STAR SCHEMA RELATIONSHIP INSTRUCTIONS:
// 1. Connect dim_stores[store] (1) ---> fact_weekly_kpis[store] (*)
// 2. Connect dim_stores[store] (1) ---> fact_anomalies[store] (*)
"""

def generate_powerbi_bundle(raw_df: pd.DataFrame, store_kpis: pd.DataFrame, anomalies: list) -> Tuple[io.BytesIO, Dict[str, str]]:
    """
    Generate Power BI star-schema tables and pack into a downloadable ZIP archive:
    - dim_stores.csv
    - fact_weekly_kpis.csv
    - fact_anomalies.csv
    - DAX_Measures_and_Setup.txt
    """
    # 1. Dim Stores
    if not raw_df.empty and "store" in raw_df.columns:
        stores = raw_df["store"].unique()
    else:
        stores = store_kpis["store"].unique() if not store_kpis.empty else []
        
    regions = {
        "Bangalore MG Rd": "South",
        "Mumbai Central": "West",
        "Pune FC Road": "West",
        "Delhi CP": "North",
        "Kolkata Park St": "East"
    }
    
    dim_stores = pd.DataFrame({
        "store": stores,
        "region": [regions.get(s, "Metro") for s in stores],
        "format": ["Flagship" if "Central" in s or "MG Rd" in s else "Standard" for s in stores]
    })
    
    # 2. Fact Weekly KPIs
    fact_kpis = store_kpis.copy()
    
    # 3. Fact Anomalies
    fact_anomalies = pd.DataFrame(anomalies)
    if "color" in fact_anomalies.columns:
        fact_anomalies = fact_anomalies.drop(columns=["color", "icon", "badge_class"], errors="ignore")

    # In-memory CSV strings
    dim_csv = dim_stores.to_csv(index=False)
    fact_kpis_csv = fact_kpis.to_csv(index=False)
    fact_anom_csv = fact_anomalies.to_csv(index=False)
    
    # Pack into zip
    zip_buffer = io.BytesIO()
    with zipfile.ZipFile(zip_buffer, "w", zipfile.ZIP_DEFLATED) as zf:
        zf.writestr("dim_stores.csv", dim_csv)
        zf.writestr("fact_weekly_kpis.csv", fact_kpis_csv)
        zf.writestr("fact_anomalies.csv", fact_anom_csv)
        zf.writestr("DAX_Measures_and_Setup.txt", DAX_SNIPPETS)
        
    zip_buffer.seek(0)
    
    csv_dict = {
        "dim_stores.csv": dim_csv,
        "fact_weekly_kpis.csv": fact_kpis_csv,
        "fact_anomalies.csv": fact_anom_csv,
        "dax_code": DAX_SNIPPETS
    }
    
    return zip_buffer, csv_dict
