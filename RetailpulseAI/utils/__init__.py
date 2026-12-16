"""
RetailPulse AI Utilities Package
"""

from utils.styles import CUSTOM_CSS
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
    build_statistical_outlier_scatter
)
from utils.icons import get_svg_icon, get_brand_logo_svg

