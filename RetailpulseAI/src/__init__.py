"""
RetailPulse AI Core Package (src)
Re-exports modules for both local execution and modular packaging.
"""

from utils.data_loader import generate_transactions, ensure_sample_csv, STORES, CATEGORIES
from utils.kpi_calculator import compute_store_weekly_kpis, compute_chain_weekly_kpis, compute_category_kpis
from utils.anomaly_detector import detect_anomalies
from utils.ai_engine import generate_executive_narrative
from utils.report_generator import export_full_report
from utils.db import init_db, insert_transactions, query_transactions, execute_custom_sql
from utils.powerbi_exporter import generate_powerbi_bundle
