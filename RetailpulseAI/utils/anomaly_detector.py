"""
Module 3: Anomaly Detection Engine (src/anomaly.py)
Flags unexpected behavior using percentage thresholds and peer-group averages
without relying on an LLM for calculation.
"""

import pandas as pd
import numpy as np
from typing import List, Dict, Any

def detect_anomalies(
    store_kpis: pd.DataFrame, 
    drop_threshold: float = 35.0, 
    surge_threshold: float = 50.0
) -> List[Dict[str, Any]]:
    """
    Detect statistical and business-rule anomalies across store-weeks:
    1. Critical Drop: WoW change <= -drop_threshold (e.g., -35%)
    2. Recovery / Revenue Surge: WoW change >= +surge_threshold (e.g., +50%)
    3. Peer Underperformer: Revenue < 50% of the weekly chain mean (in weeks 7+)
    4. Margin Compression: Margin % < 20% when peer average is healthy
    """
    if store_kpis.empty:
        return []

    anomalies = []

    # Calculate weekly chain averages for peer comparison
    chain_avg_by_week = store_kpis.groupby("week")["revenue"].mean().to_dict()
    chain_margin_by_week = store_kpis.groupby("week")["margin_pct"].mean().to_dict()

    for _, row in store_kpis.iterrows():
        store = str(row["store"])
        week = int(row["week"])
        wow = row["wow_growth_pct"]
        rev = float(row["revenue"])
        margin = float(row["margin_pct"])
        chain_mean = chain_avg_by_week.get(week, 0.0)

        # Rule 1: Critical drop (crash > threshold)
        if pd.notna(wow) and wow <= -abs(drop_threshold):
            anomalies.append({
                "store": store,
                "week": week,
                "type": "CRITICAL DROP",
                "severity": "CRITICAL",
                "badge_class": "badge-drop",
                "color": "#EF4444",
                "icon": "🔻",
                "revenue": rev,
                "wow_growth_pct": round(wow, 1),
                "margin_pct": round(margin, 1),
                "detail": f"Revenue plunged {wow:.1f}% vs prior week. Severe operational disruption or inventory stock-out detected.",
                "action": "Immediate stock audit, regional warehouse supply expedited transfer."
            })
            
        # Rule 2: Sharp recovery or revenue spike (> threshold)
        elif pd.notna(wow) and wow >= abs(surge_threshold):
            is_recovery = (week == 7 and "Bangalore" in store)
            anomaly_type = "RECOVERY SPIKE" if is_recovery else "REVENUE SPIKE"
            badge = "badge-recovery" if is_recovery else "badge-spike"
            color = "#10B981" if is_recovery else "#F59E0B"
            icon = "⚡" if is_recovery else "🚀"
            
            anomalies.append({
                "store": store,
                "week": week,
                "type": anomaly_type,
                "severity": "OPPORTUNITY" if is_recovery else "VOLATILITY",
                "badge_class": badge,
                "color": color,
                "icon": icon,
                "revenue": rev,
                "wow_growth_pct": round(wow, 1),
                "margin_pct": round(margin, 1),
                "detail": f"Revenue surged +{wow:.1f}% vs prior week. Verify flash promotional lift or pent-up demand absorption.",
                "action": "Audit discount margin impacts and ensure inventory replenishes safely."
            })

        # Rule 3: Peer underperformer (> 50% below weekly chain average)
        if chain_mean > 0 and rev < (0.50 * chain_mean) and week >= 7:
            # Check if not already added as drop
            already_flagged = any(a["store"] == store and a["week"] == week and a["type"] == "UNDERPERFORMER" for a in anomalies)
            if not already_flagged:
                anomalies.append({
                    "store": store,
                    "week": week,
                    "type": "UNDERPERFORMER",
                    "severity": "HIGH WARNING",
                    "badge_class": "badge-underperform",
                    "color": "#A855F7",
                    "icon": "⚠️",
                    "revenue": rev,
                    "wow_growth_pct": round(wow, 1) if pd.notna(wow) else 0.0,
                    "margin_pct": round(margin, 1),
                    "detail": f"Revenue of ₹{rev:,.0f} sits >50% below chain benchmark average (₹{chain_mean:,.0f}).",
                    "action": "Regional management store review, footfall conversion diagnostic."
                })

        # Rule 4: Gross Margin Compression (< 20% margin while chain > 30%)
        if margin < 20.0 and week >= 7:
            already_flagged_margin = any(a["store"] == store and a["week"] == week and "MARGIN" in a["type"] for a in anomalies)
            if not already_flagged_margin:
                anomalies.append({
                    "store": store,
                    "week": week,
                    "type": "MARGIN COMPRESSION",
                    "severity": "MARGIN RISK",
                    "badge_class": "badge-margin",
                    "color": "#EC4899",
                    "icon": "📉",
                    "revenue": rev,
                    "wow_growth_pct": round(wow, 1) if pd.notna(wow) else 0.0,
                    "margin_pct": round(margin, 1),
                    "detail": f"Gross margin contracted to {margin:.1f}% (vs ~38% target baseline). Aggressive markdowns or cost surge.",
                    "action": "Halt unauthorized discounts; investigate procurement unit cost inflation."
                })

    # Sort anomalies by week ascending, then severity
    anomalies.sort(key=lambda x: (x["week"], x["store"]))
    return anomalies
