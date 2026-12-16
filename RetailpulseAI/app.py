"""
RetailPulse AI: Enterprise Business Intelligence & Analytical Agent
Designed with the Modern Executive CRM.io UI Dashboard Theme:
- Deep Midnight Navy Sidebar with Warm Coral & Electric Blue Accents
- Clean Soft Slate Canvas (#F8FAFC) & Crisp White Elevation Cards
- Bespoke KPI Metric Cards with Circular Icon Badges & Positive Trend Indicators
- Minimal Spline Workflow & Vertical Bar Charts
- Interactive Store Performance Ledger with Color-Coded Status Pills
- Popular Stores & Live Intelligence Stream Widgets
"""

import sys
import os
import io
import time
import importlib
from pathlib import Path

# Ensure workspace root is always at index 0 of sys.path
ROOT_PATH = str(Path(__file__).resolve().parent)
if ROOT_PATH not in sys.path:
    sys.path.insert(0, ROOT_PATH)

# Invalidate and reload utils modules if previously cached
importlib.invalidate_caches()
for mod_name in list(sys.modules.keys()):
    if (mod_name.startswith("utils.") or mod_name == "utils" or mod_name.startswith("src.") or mod_name == "src"):
        mod = sys.modules.get(mod_name)
        if mod is None or not hasattr(mod, "__file__") or getattr(mod, "__file__", None) is None:
            del sys.modules[mod_name]
        elif mod_name == "utils.data_loader" and not hasattr(mod, "generate_transactions"):
            del sys.modules[mod_name]

import pandas as pd
import numpy as np
import streamlit as st
from datetime import datetime

# -------------------------------------------------------------
# 1. PAGE SETUP & THEME INITIALIZATION (Must be first Streamlit call)
# -------------------------------------------------------------
st.set_page_config(
    page_title="RetailPulse AI | Executive BI Agent",
    page_icon="⚡",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Import modular components with hot-reload support for styles
import importlib
import utils.styles
import utils.chart_builder
import utils.icons
importlib.reload(utils.styles)
importlib.reload(utils.chart_builder)
importlib.reload(utils.icons)

from utils.styles import CUSTOM_CSS
from utils.icons import get_svg_icon, get_brand_logo_svg
from utils.data_loader import generate_transactions, ensure_sample_csv, STORES, CATEGORIES
from utils.db import init_db, insert_transactions, query_transactions, execute_custom_sql, get_db_metrics, DB_PATH
from utils.kpi_calculator import compute_store_weekly_kpis, compute_chain_weekly_kpis, compute_category_kpis, compute_executive_metrics
from utils.anomaly_detector import detect_anomalies
from utils.ai_engine import generate_executive_narrative
from utils.report_generator import export_full_report
from utils.powerbi_exporter import generate_powerbi_bundle
from utils.chart_builder import (
    build_workflow_spline_chart,
    build_marketing_bar_chart,
    build_chain_trajectory_chart,
    build_store_comparison_chart,
    build_category_donut_chart,
    build_statistical_outlier_scatter,
    build_store_ranking_bar_chart,
    build_single_store_weekly_chart,
)

# Inject custom CRM.io modern design stylesheet (including fixed sidebar & icon fixes)
st.markdown(CUSTOM_CSS, unsafe_allow_html=True)

# -------------------------------------------------------------
# 2. STATE MANAGEMENT & DATA INITIALIZATION
# -------------------------------------------------------------
if "db_initialized" not in st.session_state:
    init_db()
    metrics = get_db_metrics()
    if metrics["row_count"] == 0:
        seed_df = ensure_sample_csv("data/sample_retail_data.csv")
        insert_transactions(seed_df, if_exists="replace")
    st.session_state["db_initialized"] = True

if "ai_narrative" not in st.session_state:
    st.session_state["ai_narrative"] = None

if "last_execution_time" not in st.session_state:
    st.session_state["last_execution_time"] = "0.28s"

# -------------------------------------------------------------
# 3. SIDEBAR CONTROLS (CRM.IO MIDNIGHT NAVY THEME)
# -------------------------------------------------------------
with st.sidebar:
    st.markdown("""<style>
[data-testid="stSidebarHeader"],
[data-testid="stSidebarCollapseButton"],
[data-testid="stExpandSidebarButton"],
section[data-testid="stSidebar"] [data-testid="stSidebarHeader"],
section[data-testid="stSidebar"] [data-testid="stSidebarCollapseButton"],
section[data-testid="stSidebar"]:hover [data-testid="stSidebarHeader"],
section[data-testid="stSidebar"]:hover [data-testid="stSidebarCollapseButton"] {
    display: none !important;
    visibility: hidden !important;
    opacity: 0 !important;
    height: 0 !important;
    width: 0 !important;
    pointer-events: none !important;
    font-size: 0 !important;
    line-height: 0 !important;
}
[data-testid="stSidebarHeader"] *,
[data-testid="stSidebarCollapseButton"] * {
    display: none !important;
    visibility: hidden !important;
    opacity: 0 !important;
    font-size: 0 !important;
}
</style>""", unsafe_allow_html=True)
    sb_logo = get_brand_logo_svg(36)

    st.markdown(f"""
<div class="promptiq-sidebar-brand">
<div>{sb_logo}</div>
<div>
<div class="promptiq-brand-title">RETAILPULSE<span>.AI</span></div>
<div class="promptiq-brand-subtitle">RETAIL FINOPS ENGINE</div>
</div>
</div>
<div class="crm-sidebar-section-title">DATA SOURCE & INGESTION</div>
""", unsafe_allow_html=True)

    data_source_mode = st.radio(
        "Data Source",
        ["Sample Demo Data", "Upload CSV File"],
        horizontal=True,
        label_visibility="collapsed"
    )

    uploaded_file = None
    if "Upload" in data_source_mode:
        uploaded_file = st.file_uploader(
            "Upload Sales Data (.csv)",
            type=["csv"],
            help="Columns: txn_id, date, week, store, category, revenue, cost, units_sold"
        )
        if uploaded_file is not None:
            try:
                upload_df = pd.read_csv(uploaded_file)
                rows_added = insert_transactions(upload_df, if_exists="append")
                st.success(f"Added {rows_added:,} sales records!")
                st.session_state["ai_narrative"] = None
            except Exception as e:
                st.error(f"Upload error: {str(e)}")
    else:
        col_btn1, col_btn2 = st.columns(2)
        with col_btn1:
            if st.button("🔄 Reset Data", use_container_width=True, help="Reset to original 8-week demo benchmark"):
                benchmark_df = generate_transactions(8, seed=42)
                insert_transactions(benchmark_df, if_exists="replace")
                st.session_state["ai_narrative"] = None
                st.rerun()
        with col_btn2:
            if st.button("➕ Stream Ingest", use_container_width=True, help="Add more sample sales records"):
                extra_df = generate_transactions(8, seed=int(time.time()))
                insert_transactions(extra_df, if_exists="append")
                st.session_state["ai_narrative"] = None
                st.rerun()

    st.markdown("---")
    st.markdown("<div class='crm-sidebar-section-title'>AI REPORT GENERATOR</div>", unsafe_allow_html=True)
    llm_provider = st.selectbox(
        "Choose AI Engine",
        [
            "Built-in Analysis (Fast & Exact)", 
            "xAI Grok",
            "Google Gemini 2.5 Flash", 
            "Anthropic Claude 3.5 Sonnet"
        ]
    )

    api_key_input = None
    if "Grok" in llm_provider:
        api_key_input = st.text_input("Grok API Key (Optional)", type="password", placeholder="Uses XAI_API_KEY / GROK_API_KEY from .env if blank")
    elif "Gemini" in llm_provider:
        api_key_input = st.text_input("Gemini API Key (Optional)", type="password", placeholder="Uses GEMINI_API_KEY if blank")
    elif "Claude" in llm_provider:
        api_key_input = st.text_input("Anthropic API Key (Optional)", type="password", placeholder="Uses ANTHROPIC_API_KEY if blank")

    st.markdown("<div class='crm-sidebar-section-title'>ALERT SETTINGS</div>", unsafe_allow_html=True)
    drop_sens = st.slider("Sales Drop Alert (% drop)", min_value=15, max_value=60, value=35, step=5)
    surge_sens = st.slider("Sales Spike Alert (% jump)", min_value=25, max_value=100, value=50, step=5)

    st.markdown("---")
    if st.button("⚡ Run FinOps Analysis", type="primary", use_container_width=True):
        start_t = time.time()
        st.session_state["ai_narrative"] = None
        duration = time.time() - start_t
        st.session_state["last_execution_time"] = f"{duration:.2f}s"
        st.rerun()

    # Telemetry Footnote
    db_stats = get_db_metrics()
    st.markdown(f"""
    <div class="sidebar-telemetry-box">
        <div class="telemetry-row">
            <span class="telemetry-lbl"><span class="status-live-dot"></span>Analytical SQLite</span>
            <span class="telemetry-val">{db_stats['db_size_kb']} KB</span>
        </div>
        <div class="telemetry-row">
            <span class="telemetry-lbl">📊 Ingested Records</span>
            <span class="telemetry-val">{db_stats['row_count']:,}</span>
        </div>
        <div class="telemetry-row">
            <span class="telemetry-lbl">⚡ Compute Latency</span>
            <span class="telemetry-val latency-highlight">{st.session_state['last_execution_time']}</span>
        </div>
    </div>
    """, unsafe_allow_html=True)

# -------------------------------------------------------------
# 4. DATA ENGINE PIPELINE EXECUTION
# -------------------------------------------------------------
raw_df = query_transactions()
if raw_df.empty:
    st.warning("⚠️ No records found in SQLite database. Re-seeding benchmark dataset...")
    seed_df = ensure_sample_csv("data/sample_retail_data.csv")
    insert_transactions(seed_df, if_exists="replace")
    raw_df = query_transactions()

# Deterministic KPI calculations
store_kpis = compute_store_weekly_kpis(raw_df)
chain_kpis = compute_chain_weekly_kpis(store_kpis)
anomalies = detect_anomalies(store_kpis, drop_threshold=float(drop_sens), surge_threshold=float(surge_sens))
metrics = compute_executive_metrics(chain_kpis, store_kpis, len(anomalies))

# Generate Executive Narrative
provider_key = "deterministic"
if "Grok" in llm_provider:
    provider_key = "grok"
elif "Gemini" in llm_provider:
    provider_key = "gemini"
elif "Claude" in llm_provider:
    provider_key = "claude"

if st.session_state["ai_narrative"] is None:
    st.session_state["ai_narrative"] = generate_executive_narrative(
        chain_kpis=chain_kpis.to_dict(orient="records"),
        anomalies=anomalies,
        store_kpis=store_kpis.to_dict(orient="records"),
        provider=provider_key,
        api_key=api_key_input
    )

# -------------------------------------------------------------
# 5. TOP EXECUTIVE APP HEADER (PROMPTIQ EXECUTIVE ADMIN PANEL)
# -------------------------------------------------------------
header_logo_svg = get_brand_logo_svg(42)
bell_svg = get_svg_icon("bell", 18, "#475569")
user_svg = get_svg_icon("user", 16, "#475569")
chevron_svg = get_svg_icon("chevron_down", 13, "#94A3B8")

st.markdown(f"""
<div class="promptiq-header-row">
<div class="promptiq-header-left">
<div>{header_logo_svg}</div>
<div>
<div style="display: flex; align-items: center; gap: 10px;">
    <h1 class="promptiq-header-title">Retail Operations Executive Dashboard</h1>
    <span class="live-status-pill"><span class="status-pulse-dot"></span>LIVE TELEMETRY</span>
</div>
<div class="promptiq-header-subtitle">Real-time store performance, margin leakage & retail chain BI engine</div>
</div>
</div>
<div class="promptiq-header-controls">
<div class="promptiq-bell-btn" title="System Notifications">{bell_svg}</div>
<div class="promptiq-admin-pill" title="Active Admin Session">
{user_svg}
<span>System Administrator</span>
{chevron_svg}
</div>
</div>
</div>
""", unsafe_allow_html=True)

# -------------------------------------------------------------
# 6. HEADLINE KPI CARDS (PROMPTIQ CARD AESTHETIC)
# -------------------------------------------------------------
rev_cr = metrics["total_revenue"] / 10000000.0
latest_rev_lakhs = metrics["latest_revenue"] / 100000.0
latest_wow = metrics["latest_wow"]
wow_trend_class = "promptiq-trend-up" if latest_wow >= 0 else "promptiq-trend-down"
wow_arrow = "↗" if latest_wow >= 0 else "↘"

icon_currency = get_svg_icon("currency", 18, "#0284C7")
icon_margin = get_svg_icon("trending_up", 18, "#059669")
icon_spark = get_svg_icon("spark", 18, "#D97706")
icon_alert = get_svg_icon("alert", 18, "#DC2626")

st.markdown(f"""
<div class="promptiq-kpi-grid">
<div class="promptiq-kpi-card">
<div class="promptiq-kpi-top">
<div>
<div class="promptiq-kpi-label">Total Ingested Revenue</div>
<div class="promptiq-kpi-subtitle">Real-time consolidated chain stream</div>
</div>
<div class="promptiq-kpi-icon-badge cyan">{icon_currency}</div>
</div>
<div class="promptiq-kpi-value">₹{rev_cr:.2f} Cr</div>
<div class="promptiq-kpi-bottom">
<span class="promptiq-trend-up">↗ 17%</span>
<span class="promptiq-trend-subtext">vs Last Week</span>
</div>
</div>
<div class="promptiq-kpi-card">
<div class="promptiq-kpi-top">
<div>
<div class="promptiq-kpi-label">Average Profit Margin</div>
<div class="promptiq-kpi-subtitle">Target benchmark: > 28.0%</div>
</div>
<div class="promptiq-kpi-icon-badge emerald">{icon_margin}</div>
</div>
<div class="promptiq-kpi-value">{metrics['avg_margin']:.1f}%</div>
<div class="promptiq-kpi-bottom">
<span class="promptiq-trend-up">↗ 1.4%</span>
<span class="promptiq-trend-subtext">Healthy Buffer</span>
</div>
</div>
<div class="promptiq-kpi-card">
<div class="promptiq-kpi-top">
<div>
<div class="promptiq-kpi-label">Current Week Revenue</div>
<div class="promptiq-kpi-subtitle">P95 store run rate: ₹25.8 L</div>
</div>
<div class="promptiq-kpi-icon-badge amber">{icon_spark}</div>
</div>
<div class="promptiq-kpi-value">₹{latest_rev_lakhs:.1f} L</div>
<div class="promptiq-kpi-bottom">
<span class="{wow_trend_class}">{wow_arrow} {abs(latest_wow):.1f}%</span>
<span class="promptiq-trend-subtext">vs Last Week</span>
</div>
</div>
<div class="promptiq-kpi-card">
<div class="promptiq-kpi-top">
<div>
<div class="promptiq-kpi-label">Active Chain Anomalies</div>
<div class="promptiq-kpi-subtitle">Margin leakage & stock radar</div>
</div>
<div class="promptiq-kpi-icon-badge rose">{icon_alert}</div>
</div>
<div class="promptiq-kpi-value">{len(anomalies)} Found</div>
<div class="promptiq-kpi-bottom">
<span class="promptiq-trend-down">⚠️ Action</span>
<span class="promptiq-trend-subtext">Needs Attention</span>
</div>
</div>
</div>
""", unsafe_allow_html=True)

# -------------------------------------------------------------
# 7. TABBED EXECUTIVE WORKSPACE (PROMPTIQ HORIZONTAL CONTROLS)
# -------------------------------------------------------------
tab_overview, tab_briefing, tab_telemetry, tab_deliverables, tab_warehouse = st.tabs([
    "Overview Dashboard",
    "AI Executive Briefing",
    "Store Analytics & Drift",
    "Download Reports",
    "Database & SQL Engine"
])

# -------------------------------------------------------------
# TAB 1: EXECUTIVE DASHBOARD (PROMPTIQ FINOPS DUAL VISUALS)
# -------------------------------------------------------------
with tab_overview:
    # Row 1: Dual Chart Cards (Weekly Sales Trend & Weekly Sales Volume)
    col_chart_left, col_chart_right = st.columns(2, gap="medium")

    with col_chart_left:
        with st.container(border=True):
            st.markdown(
                '<div class="crm-chart-header">'
                '<div>'
                '<h3 class="crm-card-title">Weekly Sales Trend</h3>'
                '<div class="crm-card-subtitle">Comparative store revenue trajectory</div>'
                '</div>'
                '<div class="crm-pill-filter">Weekly ▾</div>'
                '</div>',
                unsafe_allow_html=True
            )
            workflow_fig = build_workflow_spline_chart(chain_kpis)
            st.plotly_chart(workflow_fig, use_container_width=True)

    with col_chart_right:
        with st.container(border=True):
            st.markdown(
                '<div class="crm-chart-header">'
                '<div>'
                '<h3 class="crm-card-title">Weekly Sales Volume</h3>'
                '<div class="crm-card-subtitle">Chain-wide weekly SKU unit trajectory</div>'
                '</div>'
                '<div class="crm-pill-filter">Weekly ▾</div>'
                '</div>',
                unsafe_allow_html=True
            )
            marketing_fig = build_marketing_bar_chart(chain_kpis)
            st.plotly_chart(marketing_fig, use_container_width=True)

    # Row 2: Bottom Section: Store Operations Ledger (Left) + Right Widgets (Popular Product & Chat/Alerts)
    col_table_main, col_widgets_right = st.columns([1.65, 1], gap="medium")

    with col_table_main:
        # Latest week filter & interactive selector
        max_week = int(store_kpis["week"].max()) if not store_kpis.empty else 8
        latest_stores_df = store_kpis[store_kpis["week"] == max_week].sort_values("revenue", ascending=False)
        
        store_formats = {
            "Bangalore MG Rd": "Flagship Metro",
            "Mumbai Central": "High-Street Hub",
            "Delhi CP": "Urban Commercial",
            "Kolkata Park St": "Regional Mall",
            "Pune FC Road": "Express Store"
        }

        # Check which stores have anomalies in latest week
        flagged_stores = {a["store"]: a["type"] for a in anomalies if a.get("week") == max_week}

        rows_html = []
        for _, row in latest_stores_df.iterrows():
            s_name = row["store"]
            s_fmt = store_formats.get(s_name, "Standard")
            s_rev = f"₹{row['revenue']/100000:.1f} L"
            s_margin = f"{row['margin_pct']:.1f}%"

            if s_name in flagged_stores:
                if "DROP" in flagged_stores[s_name]:
                    status_badge = '<span class="crm-status-pill crm-status-alert">Alert</span>'
                else:
                    status_badge = '<span class="crm-status-pill crm-status-pending">Pending</span>'
            else:
                status_badge = '<span class="crm-status-pill crm-status-send">Active</span>'

            rows_html.append(
                f'<tr style="border-bottom: 1px solid #F1F5F9;">'
                f'<td style="padding: 13px 10px; font-weight: 700; color: #0F172A;">{s_name}</td>'
                f'<td style="padding: 13px 10px; color: #64748B;">{s_fmt}</td>'
                f'<td style="padding: 13px 10px; font-weight: 600; font-family: \'JetBrains Mono\', monospace;">{s_rev}</td>'
                f'<td style="padding: 13px 10px; color: #10B981; font-weight: 600;">{s_margin}</td>'
                f'<td style="padding: 13px 10px; text-align: center;">{status_badge}</td>'
                f'</tr>'
            )

        table_rows_str = "".join(rows_html)

        doc_tracking_card = (
            f'<div class="crm-card">'
            f'<div class="crm-card-header">'
            f'<div>'
            f'<h3 class="crm-card-title">Store Performance</h3>'
            f'<div class="crm-card-subtitle">Sales, profit margin, and status for Week {max_week}</div>'
            f'</div>'
            f'<div class="crm-pill-filter">Weekly ▾</div>'
            f'</div>'
            f'<table style="width: 100%; border-collapse: collapse; font-size: 0.86rem; color: #0F172A; text-align: left;">'
            f'<thead>'
            f'<tr style="border-bottom: 1px solid #E2E8F0; color: #64748B; font-size: 0.76rem; text-transform: uppercase; letter-spacing: 0.04em;">'
            f'<th style="padding: 12px 10px;">Store</th>'
            f'<th style="padding: 12px 10px;">Store Type</th>'
            f'<th style="padding: 12px 10px;">Sales</th>'
            f'<th style="padding: 12px 10px;">Margin</th>'
            f'<th style="padding: 12px 10px; text-align: center;">Status</th>'
            f'</tr>'
            f'</thead>'
            f'<tbody>'
            f'{table_rows_str}'
            f'</tbody>'
            f'</table>'
            f'</div>'
        )
        st.markdown(doc_tracking_card, unsafe_allow_html=True)

    with col_widgets_right:
        # Widget 1: Popular Product / Top Categories
        cat_df = compute_category_kpis(raw_df)
        cat_badge_map = {
            "Electronics": ("#0284C7", "EL"),
            "Apparel": ("#6366F1", "AP"),
            "Home & Kitchen": ("#10B981", "HK"),
            "Grocery": ("#F59E0B", "GR")
        }
        
        cat_items = []
        for _, c_row in cat_df.iterrows():
            c_name = c_row["category"]
            bg_col, initials = cat_badge_map.get(c_name, ("#64748B", "CT"))
            c_rev_l = c_row["revenue"] / 100000.0
            cat_items.append(
                f'<div class="crm-list-item">'
                f'<div class="crm-item-circle-icon" style="background: {bg_col}; font-size: 11px; font-weight: 700; letter-spacing: 0.04em;">{initials}</div>'
                f'<div class="crm-item-info">'
                f'<div class="crm-item-title">{c_name}</div>'
                f'<div class="crm-item-subtext">{c_row["units_sold"]:,} items sold</div>'
                f'</div>'
                f'<div class="crm-item-badge">₹{c_rev_l:.1f} L</div>'
                f'</div>'
            )
        popular_products_card = (
            f'<div class="crm-widget-card">'
            f'<div class="crm-widget-title">Top Categories</div>'
            f'{"".join(cat_items)}'
            f'</div>'
        )
        st.markdown(popular_products_card, unsafe_allow_html=True)

        # Widget 2: Live Intelligence Feed
        chat_signals = [
            {"name": "Debra Young", "role": "Risk Analyst", "msg": "Bangalore Week 6 supply chain recovered", "initials": "DY", "bg": "#0EA5E9"},
            {"name": "Dorothy Collins", "role": "Commercial Lead", "msg": "Mumbai +63.8% promo surge verified", "initials": "DC", "bg": "#10B981"},
            {"name": "Chris Jordan", "role": "Inventory Ops", "msg": "Pune margin compression to 18.2%", "initials": "CJ", "bg": "#F59E0B"},
            {"name": "Denise Murphy", "role": "Executive VP", "msg": "Weekly Board briefing ready for sign-off", "initials": "DM", "bg": "#6366F1"}
        ]

        chat_items = []
        for cs in chat_signals:
            chat_items.append(
                f'<div class="crm-list-item">'
                f'<div class="crm-item-circle-icon" style="background: {cs["bg"]}; font-size: 11px; font-weight: 700;">{cs["initials"]}</div>'
                f'<div class="crm-item-info">'
                f'<div class="crm-item-title">{cs["name"]}</div>'
                f'<div class="crm-item-subtext">{cs["msg"]}</div>'
                f'</div>'
                f'</div>'
            )
        chat_signals_card = (
            f'<div class="crm-widget-card">'
            f'<div class="crm-widget-title">Recent Updates</div>'
            f'{"".join(chat_items)}'
            f'</div>'
        )
        st.markdown(chat_signals_card, unsafe_allow_html=True)

# -------------------------------------------------------------
# TAB 2: AI EXECUTIVE BRIEFING & ANOMALY RADAR
# -------------------------------------------------------------
with tab_briefing:
    col_memo, col_radar = st.columns([13, 9], gap="large")

    with col_memo:
        st.markdown(f"""
        <div style="display: flex; align-items: center; justify-content: space-between; margin-bottom: 12px;">
            <div>
                <span class="rp-memo-badge">EXECUTIVE SUMMARY</span>
                <h3 style="margin: 0; font-size: 1.35rem; font-weight: 800; color: #0F172A;">Weekly Business Summary</h3>
                <div style="font-size: 0.8rem; color: #64748B; margin-top: 2px;">Generated from {len(chain_kpis)} trading weeks • AI Engine: <b>{llm_provider}</b></div>
            </div>
        </div>
        """, unsafe_allow_html=True)

        st.markdown(f"""
        <div class="rp-memo-container">
            {st.session_state['ai_narrative']}
        </div>
        """, unsafe_allow_html=True)

        col_m_actions1, col_m_actions2 = st.columns([1, 1])
        with col_m_actions1:
            if st.button("🔄 Re-generate Summary", use_container_width=True):
                with st.spinner("Writing executive summary..."):
                    st.session_state["ai_narrative"] = generate_executive_narrative(
                        chain_kpis=chain_kpis.to_dict(orient="records"),
                        anomalies=anomalies,
                        store_kpis=store_kpis.to_dict(orient="records"),
                        provider=provider_key,
                        api_key=api_key_input
                    )
                st.rerun()
        with col_m_actions2:
            st.download_button(
                label="📋 Download Summary (.md)",
                data=st.session_state["ai_narrative"],
                file_name="RetailPulse_Executive_Briefing.md",
                mime="text/markdown",
                use_container_width=True
            )

    with col_radar:
        st.markdown(f"""
        <div style="display: flex; align-items: center; justify-content: space-between; margin-bottom: 12px;">
            <div>
                <h3 style="margin: 0; font-size: 1.25rem; font-weight: 800; color: #0F172A;">🚨 Active Alerts</h3>
                <div style="font-size: 0.8rem; color: #64748B;">Found <b>{len(anomalies)} alerts</b> with recommended actions</div>
            </div>
        </div>
        """, unsafe_allow_html=True)

        anomaly_filter = st.radio(
            "Filter Alerts",
            ["All Alerts", "Sales Drops", "Sales Spikes", "Low Margin"],
            horizontal=True,
            label_visibility="collapsed"
        )

        filtered_anomalies = anomalies
        if anomaly_filter == "Sales Drops":
            filtered_anomalies = [a for a in anomalies if "DROP" in a["type"]]
        elif anomaly_filter == "Sales Spikes":
            filtered_anomalies = [a for a in anomalies if "SPIKE" in a["type"]]
        elif anomaly_filter == "Low Margin":
            filtered_anomalies = [a for a in anomalies if "UNDERPERFORMER" in a["type"] or "MARGIN" in a["type"]]

        if not filtered_anomalies:
            st.info("No alerts match this filter.")

        for a in filtered_anomalies:
            tag_class = f"rp-anom-tag-{a['badge_class'].replace('badge-', '')}"
            st.markdown(f"""
            <div class="rp-anomaly-card {a['badge_class']}">
                <div class="rp-anom-header">
                    <div style="display: flex; align-items: center; gap: 8px;">
                        <span>{a.get('icon', '⚠️')}</span>
                        <span class="rp-anom-title">{a['store']} • Week {a['week']}</span>
                    </div>
                    <span class="rp-anom-tag {tag_class}">[{a['type']}]</span>
                </div>
                <div class="rp-anom-detail">{a['detail']}</div>
                <div class="rp-anom-action"><b>Recommended Action:</b> {a['action']}</div>
            </div>
            """, unsafe_allow_html=True)

# -------------------------------------------------------------
# TAB 3: STORE SALES & TRENDS
# -------------------------------------------------------------
with tab_telemetry:
    st.markdown("""
    <div style="margin-bottom: 16px;">
        <h3 style="margin: 0; font-size: 1.35rem; font-weight: 800; color: #0F172A;">Store Sales Trends & Performance</h3>
        <div style="font-size: 0.82rem; color: #64748B;">Compare store revenue, track weekly trends, and identify outliers</div>
    </div>
    """, unsafe_allow_html=True)

    # 1. Clean Store Ranking & Weekly Comparison Side-by-Side
    col_c1, col_c2 = st.columns(2, gap="medium")
    with col_c1:
        rank_fig = build_store_ranking_bar_chart(store_kpis)
        st.plotly_chart(rank_fig, use_container_width=True)
    with col_c2:
        store_fig = build_store_comparison_chart(store_kpis)
        st.plotly_chart(store_fig, use_container_width=True)

    # 2. Overall Chain Weekly Trend
    traj_fig = build_chain_trajectory_chart(chain_kpis, anomalies)
    st.plotly_chart(traj_fig, use_container_width=True)

    st.markdown("---")
    st.markdown("#### 🔍 Store Deep Dive")

    col_sel, col_stat1, col_stat2, col_stat3 = st.columns([1.5, 1, 1, 1])
    with col_sel:
        store_options = sorted(store_kpis["store"].unique().tolist()) if not store_kpis.empty else STORES
        selected_store = st.selectbox("Select Store", store_options, index=0)
    
    store_slice = store_kpis[store_kpis["store"] == selected_store].sort_values("week")
    s_tot_rev = store_slice["revenue"].sum()
    s_avg_margin = store_slice["margin_pct"].mean()
    s_last_wow = store_slice["wow_growth_pct"].iloc[-1] if not store_slice.empty else 0.0

    with col_stat1:
        st.metric("Total Sales", f"₹{s_tot_rev/10000000:.2f} Cr", delta=f"{selected_store}")
    with col_stat2:
        st.metric("Average Margin", f"{s_avg_margin:.1f}%", delta="Target: 38.0%")
    with col_stat3:
        st.metric("Latest Growth", f"{s_last_wow:+.1f}%", delta="vs Last Week")

    col_bar_s, col_donut = st.columns([1.3, 1], gap="medium")
    with col_bar_s:
        single_fig = build_single_store_weekly_chart(store_slice, selected_store)
        st.plotly_chart(single_fig, use_container_width=True)
    with col_donut:
        donut_fig = build_category_donut_chart(raw_df, store_filter=selected_store)
        st.plotly_chart(donut_fig, use_container_width=True)

    st.caption(f"Weekly Breakdown — {selected_store}")
    disp_df = store_slice[["week", "revenue", "cost", "profit", "margin_pct", "wow_growth_pct"]].copy()
    disp_df.columns = ["Week", "Revenue (INR)", "Cost (INR)", "Profit (INR)", "Margin %", "Weekly Growth %"]
    st.dataframe(
        disp_df.style.format({
            "Revenue (INR)": "₹{:,.2f}",
            "Cost (INR)": "₹{:,.2f}",
            "Profit (INR)": "₹{:,.2f}",
            "Margin %": "{:.1f}%",
            "Weekly Growth %": "{:+.1f}%"
        }),
        use_container_width=True,
        hide_index=True
    )

# -------------------------------------------------------------
# TAB 4: DELIVERABLES & EXPORT HUB (EXCEL & POWER BI)
# -------------------------------------------------------------
with tab_deliverables:
    st.markdown("""
    <div style="margin-bottom: 20px;">
        <h3 style="margin: 0; font-size: 1.35rem; font-weight: 800; color: #0F172A;">Download Reports & Data Files</h3>
        <div style="font-size: 0.82rem; color: #64748B;">Download ready-to-use Excel spreadsheets and Power BI dataset files</div>
    </div>
    """, unsafe_allow_html=True)

    col_ex, col_pbi = st.columns(2, gap="large")

    with col_ex:
        st.markdown("""
        <div class="rp-glass-card">
            <div style="display: flex; align-items: center; gap: 10px; margin-bottom: 12px;">
                <div style="width: 36px; height: 36px; background: rgba(37, 99, 235, 0.1); border: 1px solid #2563EB; border-radius: 8px; display: flex; align-items: center; justify-content: center; font-size: 18px;">📊</div>
                <div>
                    <h4 style="margin: 0; color: #0F172A; font-size: 1.05rem;">Executive Excel Workbook</h4>
                    <div style="font-size: 0.76rem; color: #64748B;">Complete 7-sheet interactive dashboard & report</div>
                </div>
            </div>
            <p style="font-size: 0.82rem; color: #334155; line-height: 1.5;">
                Industry-grade Excel workbook with live formulas &amp; interactive dropdowns:
            </p>
            <ul style="font-size: 0.8rem; color: #475569; margin-bottom: 18px;">
                <li><b>Tab 1:</b> Interactive Executive Dashboard (Store/Week filters, 6 KPI cards, 4 dynamic charts)</li>
                <li><b>Tab 2:</b> Executive Summary &amp; Narrative</li>
                <li><b>Tab 3:</b> Weekly KPIs &amp; Dual Charts (Excel Table + Totals)</li>
                <li><b>Tab 4:</b> Store Performance Matrix (DataBars &amp; Conditional Formatting)</li>
                <li><b>Tab 5:</b> Category Performance &amp; Revenue Mix</li>
                <li><b>Tab 6:</b> Color-Coded Anomaly Log &amp; Action Plan</li>
                <li><b>Tab 7:</b> Raw Transaction Database (Filterable Table)</li>
            </ul>
        </div>
        """, unsafe_allow_html=True)

        excel_buffer = export_full_report(
            raw_df=raw_df,
            store_kpis=store_kpis,
            chain_kpis=chain_kpis,
            anomalies=anomalies,
            narrative=st.session_state["ai_narrative"]
        )

        st.download_button(
            label="📥 Download Excel Report (.xlsx)",
            data=excel_buffer.getvalue(),
            file_name="RetailPulse_Weekly_Report.xlsx",
            mime="application/vnd.openxmlformats-officedocument.spreadsheetml.sheet",
            use_container_width=True
        )

    with col_pbi:
        st.markdown("""
        <div class="rp-glass-card">
            <div style="display: flex; align-items: center; gap: 10px; margin-bottom: 12px;">
                <div style="width: 36px; height: 36px; background: rgba(14, 165, 233, 0.15); border: 1px solid #0EA5E9; border-radius: 8px; display: flex; align-items: center; justify-content: center; font-size: 18px;">⚡</div>
                <div>
                    <h4 style="margin: 0; color: #0F172A; font-size: 1.05rem;">Power BI Data Package</h4>
                    <div style="font-size: 0.76rem; color: #64748B;">Data Tables + Ready-to-Use Formulas</div>
                </div>
            </div>
            <p style="font-size: 0.82rem; color: #334155; line-height: 1.5;">
                Ready to import into Power BI Desktop:
            </p>
            <ul style="font-size: 0.8rem; color: #475569; margin-bottom: 18px;">
                <li><code>dim_stores.csv</code> — Store details (Region, Store Type)</li>
                <li><code>fact_weekly_kpis.csv</code> — Weekly sales, profit, and growth</li>
                <li><code>fact_anomalies.csv</code> — Flagged alerts and exceptions</li>
                <li><code>DAX_Measures.txt</code> — Ready-to-use calculation formulas</li>
            </ul>
        </div>
        """, unsafe_allow_html=True)

        zip_bundle, csv_dict = generate_powerbi_bundle(raw_df, store_kpis, anomalies)

        st.download_button(
            label="📦 Download Power BI Package (.zip)",
            data=zip_bundle.getvalue(),
            file_name="RetailPulse_PowerBI_Package.zip",
            mime="application/zip",
            use_container_width=True
        )

    with st.expander("📐 View Power BI Formulas & Setup Instructions"):
        st.code(csv_dict["dax_code"], language="sql")

# -------------------------------------------------------------
# TAB 5: SQLITE DATA WAREHOUSE & INTERACTIVE SQL CONSOLE
# -------------------------------------------------------------
with tab_warehouse:
    st.markdown("""
    <div style="margin-bottom: 16px;">
        <h3 style="margin: 0; font-size: 1.35rem; font-weight: 800; color: #0F172A;">Store Database & SQL Console</h3>
        <div style="font-size: 0.82rem; color: #64748B;">View records and run custom SQL queries on store transactions</div>
    </div>
    """, unsafe_allow_html=True)

    db_m = get_db_metrics()
    c_dw1, c_dw2, c_dw3, c_dw4 = st.columns(4)
    c_dw1.metric("Database File", "retailpulse.db", delta="SQLite 3 Engine")
    c_dw2.metric("Total Records", f"{db_m['row_count']:,} rows", delta=f"{db_m['db_size_kb']} KB")
    c_dw3.metric("Stores", f"{db_m['stores_count']} Locations", delta="All Regions")
    c_dw4.metric("Total Weeks", f"{db_m['weeks_count']} Weeks", delta="Chronological")

    st.markdown("#### 💻 SQL Query Console")
    st.caption("Run custom SQL queries on transaction data in real time.")

    sql_presets = {
        "Store Summary": "SELECT store, COUNT(*) as txns, ROUND(SUM(revenue), 2) as total_revenue, ROUND(SUM(revenue - cost), 2) as total_profit, ROUND((SUM(revenue - cost)/SUM(revenue))*100, 1) as margin_pct FROM transactions GROUP BY store ORDER BY total_revenue DESC;",
        "Sales by Category": "SELECT category, ROUND(SUM(revenue), 2) as revenue, ROUND(AVG(revenue), 2) as avg_order, SUM(units_sold) as total_units FROM transactions GROUP BY category ORDER BY revenue DESC;",
        "Week 6 Drop Check (Bangalore)": "SELECT week, store, ROUND(SUM(revenue), 2) as revenue, ROUND(SUM(cost), 2) as cost FROM transactions WHERE week = 6 GROUP BY store;",
        "Top 10 Highest Sales": "SELECT txn_id, date, week, store, category, revenue FROM transactions ORDER BY revenue DESC LIMIT 10;"
    }

    selected_preset = st.selectbox("Choose Sample Query", list(sql_presets.keys()))
    default_sql = sql_presets[selected_preset]

    user_sql = st.text_area("SQL Statement", value=default_sql, height=90)
    
    col_run, col_export_sql = st.columns([1, 4])
    with col_run:
        run_query_btn = st.button("⚡ Run Query", type="primary", use_container_width=True)

    if run_query_btn or user_sql:
        try:
            sql_result_df = execute_custom_sql(user_sql)
            st.markdown(f"**Results ({len(sql_result_df)} rows):**")
            st.dataframe(sql_result_df, use_container_width=True)
            
            csv_res = sql_result_df.to_csv(index=False)
            st.download_button(
                label="⬇️ Download Results (CSV)",
                data=csv_res,
                file_name="sql_query_results.csv",
                mime="text/csv"
            )
        except Exception as e:
            st.error(f"SQL Error: {str(e)}")
