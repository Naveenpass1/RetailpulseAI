"""
Module 2: Deterministic KPI Engine (src/kpi_engine.py)
Computes store-level, category-level, and chain-level aggregations
using vectorized Pandas operations without relying on LLMs for calculations.
"""

import pandas as pd
import numpy as np
from typing import Dict, Any

def compute_store_weekly_kpis(df: pd.DataFrame) -> pd.DataFrame:
    """
    Group raw transactions by store and week, computing:
    - revenue, cost, units_sold
    - profit = revenue - cost
    - margin_pct = (profit / revenue) * 100
    - wow_growth_pct = pct_change(revenue) * 100 within each store
    """
    if df.empty:
        return pd.DataFrame(columns=[
            "store", "week", "revenue", "cost", "units_sold", 
            "profit", "margin_pct", "wow_growth_pct"
        ])

    grouped = df.groupby(["store", "week"]).agg(
        revenue=("revenue", "sum"),
        cost=("cost", "sum"),
        units_sold=("units_sold", "sum")
    ).reset_index()

    # Calculate profit and margin percentage
    grouped["profit"] = grouped["revenue"] - grouped["cost"]
    grouped["margin_pct"] = np.where(
        grouped["revenue"] > 0,
        (grouped["profit"] / grouped["revenue"]) * 100.0,
        0.0
    )

    # Sort deterministically by store and week
    grouped = grouped.sort_values(by=["store", "week"]).reset_index(drop=True)
    
    # Calculate Week-over-Week (WoW) Growth %
    grouped["wow_growth_pct"] = grouped.groupby("store")["revenue"].pct_change() * 100.0

    return grouped

def compute_chain_weekly_kpis(store_kpis: pd.DataFrame) -> pd.DataFrame:
    """
    Aggregate store weekly KPIs to entire chain level per week:
    - total revenue, cost, units
    - chain profit & margin_pct
    - chain wow_growth_pct
    """
    if store_kpis.empty:
        return pd.DataFrame(columns=[
            "week", "revenue", "cost", "units_sold", 
            "profit", "margin_pct", "wow_growth_pct"
        ])

    chain = store_kpis.groupby("week").agg(
        revenue=("revenue", "sum"),
        cost=("cost", "sum"),
        units_sold=("units_sold", "sum")
    ).reset_index()

    chain["profit"] = chain["revenue"] - chain["cost"]
    chain["margin_pct"] = np.where(
        chain["revenue"] > 0,
        (chain["profit"] / chain["revenue"]) * 100.0,
        0.0
    )
    chain = chain.sort_values(by="week").reset_index(drop=True)
    chain["wow_growth_pct"] = chain["revenue"].pct_change() * 100.0
    
    return chain

def compute_category_kpis(df: pd.DataFrame) -> pd.DataFrame:
    """Compute category performance breakdown across the entire network."""
    if df.empty or "category" not in df.columns:
        return pd.DataFrame()
        
    cat_df = df.groupby("category").agg(
        revenue=("revenue", "sum"),
        cost=("cost", "sum"),
        units_sold=("units_sold", "sum")
    ).reset_index()
    
    cat_df["profit"] = cat_df["revenue"] - cat_df["cost"]
    cat_df["margin_pct"] = (cat_df["profit"] / cat_df["revenue"]) * 100.0
    cat_df["revenue_share_pct"] = (cat_df["revenue"] / cat_df["revenue"].sum()) * 100.0
    cat_df = cat_df.sort_values(by="revenue", ascending=False).reset_index(drop=True)
    return cat_df

def compute_executive_metrics(chain_kpis: pd.DataFrame, store_kpis: pd.DataFrame, anomalies_count: int) -> Dict[str, Any]:
    """
    Compute headline figures for top-level executive status cards:
    Total Revenue, Chain Margin, Latest WoW Growth, Best Store, Time Saved.
    """
    if chain_kpis.empty:
        return {
            "total_revenue": 0.0,
            "latest_revenue": 0.0,
            "avg_margin": 0.0,
            "latest_wow": 0.0,
            "anomalies_count": 0,
            "top_store": "N/A",
            "time_saved_hours": 3.9
        }
        
    total_rev = chain_kpis["revenue"].sum()
    latest_rev = chain_kpis["revenue"].iloc[-1]
    avg_margin = (chain_kpis["profit"].sum() / total_rev * 100.0) if total_rev > 0 else 0.0
    latest_wow = chain_kpis["wow_growth_pct"].iloc[-1] if pd.notna(chain_kpis["wow_growth_pct"].iloc[-1]) else 0.0
    
    # Identify top store by total revenue
    store_totals = store_kpis.groupby("store")["revenue"].sum().sort_values(ascending=False)
    top_store = store_totals.index[0] if not store_totals.empty else "N/A"
    
    return {
        "total_revenue": total_rev,
        "latest_revenue": latest_rev,
        "avg_margin": avg_margin,
        "latest_wow": latest_wow,
        "anomalies_count": anomalies_count,
        "top_store": top_store,
        "time_saved_hours": 3.9
    }
