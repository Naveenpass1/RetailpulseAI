from utils.report_generator import export_full_report

def generate_excel_with_chart(chain_kpis, anomalies, output_path="output/weekly_report.xlsx"):
    import os
    import pandas as pd
    os.makedirs(os.path.dirname(output_path), exist_ok=True)
    # Lightweight wrapper matching the doc's quick function
    dummy_raw = pd.DataFrame()
    dummy_store = pd.DataFrame()
    export_full_report(dummy_raw, dummy_store, chain_kpis, anomalies, "RetailPulse AI Report", output_path=output_path)
