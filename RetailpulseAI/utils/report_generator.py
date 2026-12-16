"""
Module 5: OpenPyXL Industry-Grade Interactive Excel Dashboard & Report Builder
Constructs a boardroom-ready multi-tab executive deliverable:
- Tab 1: Executive Dashboard (Interactive Store & Week dropdowns, 6 KPI cards with sub-metrics,
         4 custom-styled dynamic charts, Store Leaderboard, and Critical Anomaly Highlights)
- Tab 2: Executive Summary (Structured McKinsey-grade briefing memo)
- Tab 3: Weekly KPIs (Excel Table, Totals row, conditional formatting, dual charts)
- Tab 4: Store Performance (Excel Table, live Profit/Margin formulas, DataBars & WoW conditional formatting)
- Tab 5: Category Performance (Excel Table, Share %, Margin %, Category Revenue BarChart)
- Tab 6: Anomaly Log (Excel Table, severity-coded rows, wrapped diagnosis & action plan)
- Tab 7: Raw Data (Filterable Excel Table of ingested transactions)
- Hidden Model Tab: Dashboard Model (Dynamic SUMIFS tables & dropdown lists powering Tab 1)
"""

import io
from datetime import datetime
from typing import List, Dict, Any, Union

import pandas as pd
from openpyxl import Workbook
from openpyxl.styles import Font, PatternFill, Alignment, Border, Side
from openpyxl.chart import BarChart, LineChart, DoughnutChart, Reference
from openpyxl.chart.label import DataLabelList
from openpyxl.formatting.rule import CellIsRule, DataBarRule
from openpyxl.utils import get_column_letter
from openpyxl.worksheet.datavalidation import DataValidation
from openpyxl.worksheet.table import Table, TableStyleInfo


# ---------------------------------------------------------------------------
# Corporate Fintech / Executive Design System
# ---------------------------------------------------------------------------
NAVY_DARK = "0F172A"
NAVY_MED = "1E293B"
BLUE_ACCENT = "2563EB"
INDIGO_ACCENT = "4F46E5"
CYAN_ACCENT = "0891B2"
EMERALD = "059669"
AMBER = "D97706"
CRIMSON = "DC2626"
SLATE_BG = "F1F5F9"
CARD_BG = "FFFFFF"
BORDER_LIGHT = "CBD5E1"
TEXT_DARK = "0F172A"
TEXT_MUTED = "64748B"

FILL_NAVY = PatternFill(start_color=NAVY_DARK, end_color=NAVY_DARK, fill_type="solid")
FILL_NAVY_MED = PatternFill(start_color=NAVY_MED, end_color=NAVY_MED, fill_type="solid")
FILL_BLUE = PatternFill(start_color=BLUE_ACCENT, end_color=BLUE_ACCENT, fill_type="solid")
FILL_SLATE = PatternFill(start_color=SLATE_BG, end_color=SLATE_BG, fill_type="solid")
FILL_WHITE = PatternFill(start_color=CARD_BG, end_color=CARD_BG, fill_type="solid")
FILL_FILTER = PatternFill(start_color="EFF6FF", end_color="EFF6FF", fill_type="solid")
FILL_TOTAL = PatternFill(start_color="E2E8F0", end_color="E2E8F0", fill_type="solid")
FILL_SUBHEADER = PatternFill(start_color="F8FAFC", end_color="F8FAFC", fill_type="solid")

FONT_BANNER_TITLE = Font(name="Calibri", size=18, bold=True, color="FFFFFF")
FONT_BANNER_SUB = Font(name="Calibri", size=10, italic=True, color="CBD5E1")
FONT_SECTION = Font(name="Calibri", size=11, bold=True, color=NAVY_DARK)
FONT_HEADER = Font(name="Calibri", size=10, bold=True, color="FFFFFF")
FONT_NORMAL = Font(name="Calibri", size=10, color=TEXT_DARK)
FONT_MUTED = Font(name="Calibri", size=9, italic=True, color=TEXT_MUTED)
FONT_KPI_LABEL = Font(name="Calibri", size=9, bold=True, color=TEXT_MUTED)
FONT_KPI_VAL = Font(name="Calibri", size=16, bold=True, color=NAVY_DARK)
FONT_KPI_SUB = Font(name="Calibri", size=8, italic=True, color=TEXT_MUTED)
FONT_FILTER_LBL = Font(name="Calibri", size=9, bold=True, color=NAVY_DARK)
FONT_FILTER_VAL = Font(name="Calibri", size=11, bold=True, color=BLUE_ACCENT)

THIN_SIDE = Side(style="thin", color=BORDER_LIGHT)
MED_NAVY_SIDE = Side(style="medium", color=NAVY_DARK)

BORDER_CELL = Border(left=THIN_SIDE, right=THIN_SIDE, top=THIN_SIDE, bottom=THIN_SIDE)
BORDER_TOTAL = Border(top=THIN_SIDE, bottom=MED_NAVY_SIDE, left=THIN_SIDE, right=THIN_SIDE)


def _add_excel_table(ws, table_name: str, max_row: int, max_col: int, style_name: str = "TableStyleMedium2") -> None:
    """Attach an official Excel Table with AutoFilter and banded rows when data exists."""
    if max_row < 2 or max_col < 1:
        return
    ref = f"A1:{get_column_letter(max_col)}{max_row}"
    tab = Table(displayName=table_name, ref=ref)
    tab.tableStyleInfo = TableStyleInfo(
        name=style_name,
        showFirstColumn=False,
        showLastColumn=False,
        showRowStripes=True,
        showColumnStripes=False,
    )
    ws.add_table(tab)


def _auto_fit_columns(ws, min_width: int = 12, max_width: int = 48) -> None:
    """Auto-adjust column widths based on cell values."""
    for col in ws.columns:
        col_letter = get_column_letter(col[0].column)
        max_len = 0
        for cell in col:
            val = str(cell.value or "")
            if val.startswith("="):
                continue
            max_len = max(max_len, len(val))
        ws.column_dimensions[col_letter].width = min(max(max_len + 4, min_width), max_width)


def _draw_kpi_card(
    ws,
    start_col: int,
    end_col: int,
    start_row: int,
    label: str,
    formula: str,
    num_format: str,
    sub_formula: str,
    accent_color: str = BLUE_ACCENT,
) -> None:
    """Render a 4-row executive KPI card with top accent bar, value, and live sub-metric."""
    top_border = Border(
        left=THIN_SIDE,
        right=THIN_SIDE,
        top=Side(style="thick", color=accent_color),
    )
    mid_border = Border(left=THIN_SIDE, right=THIN_SIDE)
    bot_border = Border(left=THIN_SIDE, right=THIN_SIDE, bottom=THIN_SIDE)

    ws.merge_cells(start_row=start_row, start_column=start_col, end_row=start_row, end_column=end_col)
    ws.merge_cells(start_row=start_row + 1, start_column=start_col, end_row=start_row + 2, end_column=end_col)
    ws.merge_cells(start_row=start_row + 3, start_column=start_col, end_row=start_row + 3, end_column=end_col)

    lbl_cell = ws.cell(row=start_row, column=start_col, value=label.upper())
    lbl_cell.font = FONT_KPI_LABEL
    lbl_cell.alignment = Alignment(horizontal="center", vertical="center")

    val_cell = ws.cell(row=start_row + 1, column=start_col, value=formula)
    val_cell.font = FONT_KPI_VAL
    val_cell.number_format = num_format
    val_cell.alignment = Alignment(horizontal="center", vertical="center")

    sub_cell = ws.cell(row=start_row + 3, column=start_col, value=sub_formula)
    sub_cell.font = FONT_KPI_SUB
    sub_cell.alignment = Alignment(horizontal="center", vertical="center")

    for r in range(start_row, start_row + 4):
        for c in range(start_col, end_col + 1):
            cell = ws.cell(row=r, column=c)
            cell.fill = FILL_WHITE
            if r == start_row:
                cell.border = top_border
            elif r == start_row + 3:
                cell.border = bot_border
            else:
                cell.border = mid_border


def _style_series(chart, colors: List[str]) -> None:
    """Apply corporate solid fill colors to chart series."""
    for idx, s in enumerate(chart.series):
        color = colors[idx % len(colors)]
        s.graphicalProperties.solidFill = color
        s.graphicalProperties.line.solidFill = color


def export_full_report(
    raw_df: pd.DataFrame,
    store_kpis: pd.DataFrame,
    chain_kpis: pd.DataFrame,
    anomalies: List[Dict[str, Any]],
    narrative: str,
    output_path: Union[str, io.BytesIO, None] = None,
) -> io.BytesIO:
    """
    Build an industry-grade 7-tab interactive Excel dashboard & executive report.
    """
    wb = Workbook()

    stores_list = sorted(store_kpis["store"].dropna().unique().tolist()) if not store_kpis.empty else []
    weeks_list = sorted([int(w) for w in chain_kpis["week"].dropna().unique().tolist()]) if not chain_kpis.empty else []
    categories_list = sorted(raw_df["category"].dropna().unique().tolist()) if (not raw_df.empty and "category" in raw_df.columns) else []

    store_rows = max(len(store_kpis) + 1, 2)
    raw_rows = max(len(raw_df) + 1, 2)
    anom_rows = max(len(anomalies) + 1, 2)

    # ------------------------------------------------------------------
    # TAB 1: EXECUTIVE DASHBOARD
    # ------------------------------------------------------------------
    ws_dash = wb.active
    ws_dash.title = "Executive Dashboard"
    ws_dash.views.sheetView[0].showGridLines = False
    ws_dash.page_setup.orientation = ws_dash.ORIENTATION_LANDSCAPE
    ws_dash.page_setup.fitToWidth = 1
    ws_dash.page_setup.fitToHeight = 1
    ws_dash.sheet_properties.pageSetUpPr.fitToPage = True

    # Paint subtle slate canvas
    for r in range(1, 62):
        for c in range(1, 16):
            ws_dash.cell(row=r, column=c).fill = FILL_SLATE

    # Header Banner (Rows 1-2) + Electric Blue Accent Line (Row 3)
    ws_dash.merge_cells("B1:N1")
    ws_dash.merge_cells("B2:N2")
    ws_dash["B1"] = "RETAILPULSE AI  |  EXECUTIVE PERFORMANCE DASHBOARD"
    ws_dash["B1"].font = FONT_BANNER_TITLE
    ws_dash["B1"].alignment = Alignment(horizontal="left", vertical="center", indent=1)
    ws_dash["B2"] = (
        f"Enterprise Retail Intelligence  •  Generated {datetime.now().strftime('%d %b %Y, %H:%M')}  •  "
        "Interactive Store & Week Slicers Active"
    )
    ws_dash["B2"].font = FONT_BANNER_SUB
    ws_dash["B2"].alignment = Alignment(horizontal="left", vertical="center", indent=1)
    ws_dash.row_dimensions[1].height = 30
    ws_dash.row_dimensions[2].height = 20
    ws_dash.row_dimensions[3].height = 4
    for r in (1, 2):
        for c in range(2, 15):
            ws_dash.cell(row=r, column=c).fill = FILL_NAVY
    for c in range(2, 15):
        ws_dash.cell(row=3, column=c).fill = FILL_BLUE

    # Interactive Filter Bar (Row 5)
    ws_dash.row_dimensions[4].height = 8
    ws_dash.row_dimensions[5].height = 26
    for c in range(2, 15):
        ws_dash.cell(row=5, column=c).fill = FILL_WHITE
        ws_dash.cell(row=5, column=c).border = BORDER_CELL

    ws_dash["B5"] = "STORE FILTER:"
    ws_dash["B5"].font = FONT_FILTER_LBL
    ws_dash["B5"].alignment = Alignment(horizontal="right", vertical="center")

    ws_dash.merge_cells("C5:E5")
    ws_dash["C5"] = "All Stores"
    ws_dash["C5"].font = FONT_FILTER_VAL
    ws_dash["C5"].alignment = Alignment(horizontal="center", vertical="center")
    for c in range(3, 6):
        ws_dash.cell(row=5, column=c).fill = FILL_FILTER

    ws_dash["G5"] = "WEEK FILTER:"
    ws_dash["G5"].font = FONT_FILTER_LBL
    ws_dash["G5"].alignment = Alignment(horizontal="right", vertical="center")

    ws_dash.merge_cells("H5:J5")
    ws_dash["H5"] = "All Weeks"
    ws_dash["H5"].font = FONT_FILTER_VAL
    ws_dash["H5"].alignment = Alignment(horizontal="center", vertical="center")
    for c in range(8, 11):
        ws_dash.cell(row=5, column=c).fill = FILL_FILTER

    ws_dash.merge_cells("L5:N5")
    ws_dash["L5"] = '="Active View: " & C5 & "  |  " & H5'
    ws_dash["L5"].font = FONT_MUTED
    ws_dash["L5"].alignment = Alignment(horizontal="center", vertical="center")

    # KPI Cards (Rows 7-10)
    ws_dash.row_dimensions[6].height = 10
    ws_dash.row_dimensions[7].height = 18
    ws_dash.row_dimensions[8].height = 22
    ws_dash.row_dimensions[9].height = 6
    ws_dash.row_dimensions[10].height = 16

    rev_formula = (
        f"=SUMIFS('Store Performance'!$C$2:$C${store_rows},"
        f"'Store Performance'!$A$2:$A${store_rows},IF($C$5=\"All Stores\",\"*\",$C$5),"
        f"'Store Performance'!$B$2:$B${store_rows},IF($H$5=\"All Weeks\",\"*\",$H$5))"
    )
    profit_formula = (
        f"=SUMIFS('Store Performance'!$E$2:$E${store_rows},"
        f"'Store Performance'!$A$2:$A${store_rows},IF($C$5=\"All Stores\",\"*\",$C$5),"
        f"'Store Performance'!$B$2:$B${store_rows},IF($H$5=\"All Weeks\",\"*\",$H$5))"
    )
    margin_formula = "=IF(B8>0,D8/B8,0)"
    units_formula = (
        f"=SUMIFS('Store Performance'!$H$2:$H${store_rows},"
        f"'Store Performance'!$A$2:$A${store_rows},IF($C$5=\"All Stores\",\"*\",$C$5),"
        f"'Store Performance'!$B$2:$B${store_rows},IF($H$5=\"All Weeks\",\"*\",$H$5))"
    )

    raw_cols = list(raw_df.columns) if not raw_df.empty else []
    raw_store_col = get_column_letter(raw_cols.index("store") + 1) if "store" in raw_cols else "D"
    raw_week_col = get_column_letter(raw_cols.index("week") + 1) if "week" in raw_cols else "C"
    txn_formula = (
        f"=COUNTIFS('Raw Data'!${raw_store_col}$2:${raw_store_col}${raw_rows},"
        f"IF($C$5=\"All Stores\",\"*\",$C$5),"
        f"'Raw Data'!${raw_week_col}$2:${raw_week_col}${raw_rows},"
        f"IF($H$5=\"All Weeks\",\">0\",VALUE(SUBSTITUTE($H$5,\"Week \",\"\"))))"
    )
    anom_formula = (
        f"=COUNTIFS('Anomaly Log'!$A$2:$A${anom_rows},"
        f"IF($C$5=\"All Stores\",\"*\",$C$5),"
        f"'Anomaly Log'!$B$2:$B${anom_rows},"
        f"IF($H$5=\"All Weeks\",\"*\",$H$5))"
    )

    _draw_kpi_card(
        ws_dash, 2, 3, 7, "Total Revenue (INR)", rev_formula, "₹#,##0",
        '="Avg/Txn: ₹" & TEXT(IF(J8>0,B8/J8,0),"#,##0")', BLUE_ACCENT,
    )
    _draw_kpi_card(
        ws_dash, 4, 5, 7, "Gross Profit (INR)", profit_formula, "₹#,##0",
        '="Net Margin: " & TEXT(F8,"0.0%")', EMERALD,
    )
    _draw_kpi_card(
        ws_dash, 6, 7, 7, "Gross Margin %", margin_formula, "0.0%",
        '=IF(F8>=0.38,"▲ Above 38% Target","▼ Below 38% Target")', INDIGO_ACCENT,
    )
    _draw_kpi_card(
        ws_dash, 8, 9, 7, "Total Units Sold", units_formula, "#,##0",
        '="Units/Txn: " & TEXT(IF(J8>0,H8/J8,0),"0.0")', CYAN_ACCENT,
    )
    _draw_kpi_card(
        ws_dash, 10, 11, 7, "Transactions", txn_formula, "#,##0",
        f'="Stores: {len(stores_list)}  |  Weeks: {len(weeks_list)}"', AMBER,
    )
    _draw_kpi_card(
        ws_dash, 12, 14, 7, "Flagged Anomalies", anom_formula, "#,##0",
        '=IF(L8>0,"⚠ Review Required","✓ All Normal")', CRIMSON,
    )

    ws_dash.row_dimensions[11].height = 10

    dash_widths = {
        "A": 3, "B": 15, "C": 15, "D": 15, "E": 15, "F": 15, "G": 15,
        "H": 15, "I": 15, "J": 15, "K": 15, "L": 15, "M": 15, "N": 15, "O": 3,
    }
    for col_l, w in dash_widths.items():
        ws_dash.column_dimensions[col_l].width = w

    # ------------------------------------------------------------------
    # TAB 2: EXECUTIVE SUMMARY
    # ------------------------------------------------------------------
    ws_exec = wb.create_sheet(title="Executive Summary")
    ws_exec.views.sheetView[0].showGridLines = False

    ws_exec.merge_cells("A1:D1")
    ws_exec.merge_cells("A2:D2")
    ws_exec["A1"] = "RetailPulse AI — Executive Leadership Briefing"
    ws_exec["A1"].font = FONT_BANNER_TITLE
    ws_exec["A1"].alignment = Alignment(horizontal="left", vertical="center", indent=1)
    ws_exec["A2"] = f"Automated Operational Telemetry & Synthesis  •  Generated {datetime.now().strftime('%d %b %Y')}"
    ws_exec["A2"].font = FONT_BANNER_SUB
    ws_exec["A2"].alignment = Alignment(horizontal="left", vertical="center", indent=1)
    for r in (1, 2):
        ws_exec.row_dimensions[r].height = 28 if r == 1 else 20
        for c in range(1, 5):
            ws_exec.cell(row=r, column=c).fill = FILL_NAVY

    row_idx = 4
    for line in (narrative or "").split("\n"):
        line_clean = line.strip()
        if not line_clean:
            row_idx += 1
            continue
        ws_exec.merge_cells(start_row=row_idx, start_column=1, end_row=row_idx, end_column=4)
        cell = ws_exec.cell(row=row_idx, column=1)
        if line_clean.startswith("### ") or line_clean.startswith("## ") or line_clean.startswith("# "):
            cell.value = line_clean.lstrip("# ").upper()
            cell.font = FONT_SECTION
            cell.fill = FILL_FILTER
            ws_exec.row_dimensions[row_idx].height = 24
        elif line_clean.startswith("- ") or line_clean.startswith("* "):
            cell.value = f"  •  {line_clean[2:]}"
            cell.font = FONT_NORMAL
            ws_exec.row_dimensions[row_idx].height = max(20, (len(line_clean) // 95 + 1) * 16)
        else:
            cell.value = line_clean
            cell.font = FONT_NORMAL
            ws_exec.row_dimensions[row_idx].height = max(20, (len(line_clean) // 95 + 1) * 16)
        cell.alignment = Alignment(horizontal="left", vertical="center", wrap_text=True)
        row_idx += 1

    for col_l in ("A", "B", "C", "D"):
        ws_exec.column_dimensions[col_l].width = 30

    # ------------------------------------------------------------------
    # TAB 3: WEEKLY KPIS (Excel Table + Totals + Dual Native Charts)
    # ------------------------------------------------------------------
    ws_chain = wb.create_sheet(title="Weekly KPIs")
    ws_chain.freeze_panes = "A2"
    headers_chain = ["Week", "Revenue (INR)", "Cost (INR)", "Profit (INR)", "Margin %", "WoW Growth %"]
    ws_chain.append(headers_chain)

    for cell in ws_chain[1]:
        cell.font = FONT_HEADER
        cell.fill = FILL_NAVY
        cell.alignment = Alignment(horizontal="center", vertical="center")
        cell.border = BORDER_CELL
    ws_chain.row_dimensions[1].height = 24

    for idx, (_, row) in enumerate(chain_kpis.iterrows(), start=2):
        ws_chain.append([
            f"Week {int(row['week'])}",
            round(float(row["revenue"]), 2),
            round(float(row["cost"]), 2),
            f"=B{idx}-C{idx}",
            f"=IF(B{idx}>0,D{idx}/B{idx},0)",
            round(float(row["wow_growth_pct"]) / 100.0, 4) if pd.notna(row.get("wow_growth_pct")) else 0.0,
        ])

    for r in range(2, len(chain_kpis) + 2):
        for c in range(1, 7):
            cell = ws_chain.cell(row=r, column=c)
            cell.font = FONT_NORMAL
            cell.border = BORDER_CELL
            if c in (2, 3, 4):
                cell.number_format = "₹#,##0.00"
                cell.alignment = Alignment(horizontal="right", vertical="center")
            elif c in (5, 6):
                cell.number_format = "0.0%"
                cell.alignment = Alignment(horizontal="right", vertical="center")
            else:
                cell.alignment = Alignment(horizontal="center", vertical="center")

    _add_excel_table(ws_chain, "tbl_weekly_kpis", len(chain_kpis) + 1, 6)

    tot_r = len(chain_kpis) + 2
    if not chain_kpis.empty:
        ws_chain.cell(row=tot_r, column=1, value="TOTAL / AVG")
        ws_chain.cell(row=tot_r, column=2, value=f"=SUM(B2:B{tot_r - 1})").number_format = "₹#,##0.00"
        ws_chain.cell(row=tot_r, column=3, value=f"=SUM(C2:C{tot_r - 1})").number_format = "₹#,##0.00"
        ws_chain.cell(row=tot_r, column=4, value=f"=SUM(D2:D{tot_r - 1})").number_format = "₹#,##0.00"
        ws_chain.cell(row=tot_r, column=5, value=f"=IF(B{tot_r}>0,D{tot_r}/B{tot_r},0)").number_format = "0.0%"
        ws_chain.cell(row=tot_r, column=6, value=f"=AVERAGE(F2:F{tot_r - 1})").number_format = "0.0%"
        for c in range(1, 7):
            cell = ws_chain.cell(row=tot_r, column=c)
            cell.font = Font(name="Calibri", size=10, bold=True, color=NAVY_DARK)
            cell.fill = FILL_TOTAL
            cell.border = BORDER_TOTAL

        ws_chain.conditional_formatting.add(
            f"F2:F{tot_r - 1}",
            CellIsRule(operator="lessThan", formula=["0"], fill=PatternFill(start_color="FEE2E2", end_color="FEE2E2", fill_type="solid"), font=Font(color=CRIMSON, bold=True)),
        )
        ws_chain.conditional_formatting.add(
            f"F2:F{tot_r - 1}",
            CellIsRule(operator="greaterThan", formula=["0"], fill=PatternFill(start_color="DCFCE7", end_color="DCFCE7", fill_type="solid"), font=Font(color=EMERALD, bold=True)),
        )

        c_rev = BarChart()
        c_rev.type = "col"
        c_rev.grouping = "clustered"
        c_rev.title = "Weekly Chain Revenue vs. Profit (INR)"
        c_rev.y_axis.title = "Amount (INR)"
        c_rev.x_axis.title = "Week"
        c_rev.width = 18
        c_rev.height = 11
        c_rev.legend.position = "b"
        c_rev.add_data(Reference(ws_chain, min_col=2, max_col=2, min_row=1, max_row=tot_r - 1), titles_from_data=True)
        c_rev.add_data(Reference(ws_chain, min_col=4, max_col=4, min_row=1, max_row=tot_r - 1), titles_from_data=True)
        c_rev.set_categories(Reference(ws_chain, min_col=1, min_row=2, max_row=tot_r - 1))
        _style_series(c_rev, [BLUE_ACCENT, EMERALD])
        ws_chain.add_chart(c_rev, "H2")

        c_mgn = LineChart()
        c_mgn.title = "Weekly Gross Margin % Trajectory"
        c_mgn.y_axis.title = "Margin %"
        c_mgn.width = 18
        c_mgn.height = 10
        c_mgn.legend.position = "b"
        c_mgn.add_data(Reference(ws_chain, min_col=5, min_row=1, max_row=tot_r - 1), titles_from_data=True)
        c_mgn.set_categories(Reference(ws_chain, min_col=1, min_row=2, max_row=tot_r - 1))
        _style_series(c_mgn, [INDIGO_ACCENT])
        ws_chain.add_chart(c_mgn, "H21")

    _auto_fit_columns(ws_chain)

    # ------------------------------------------------------------------
    # TAB 4: STORE PERFORMANCE (Excel Table + Live Formulas + DataBars)
    # ------------------------------------------------------------------
    ws_store = wb.create_sheet(title="Store Performance")
    ws_store.freeze_panes = "A2"
    headers_store = ["Store", "Week", "Revenue (INR)", "Cost (INR)", "Profit (INR)", "Margin %", "WoW %", "Units Sold"]
    ws_store.append(headers_store)

    for cell in ws_store[1]:
        cell.font = FONT_HEADER
        cell.fill = FILL_NAVY
        cell.alignment = Alignment(horizontal="center", vertical="center")
        cell.border = BORDER_CELL
    ws_store.row_dimensions[1].height = 24

    for idx, (_, row) in enumerate(store_kpis.iterrows(), start=2):
        ws_store.append([
            str(row["store"]),
            f"Week {int(row['week'])}",
            round(float(row["revenue"]), 2),
            round(float(row["cost"]), 2),
            f"=C{idx}-D{idx}",
            f"=IF(C{idx}>0,E{idx}/C{idx},0)",
            round(float(row["wow_growth_pct"]) / 100.0, 4) if pd.notna(row.get("wow_growth_pct")) else 0.0,
            int(row["units_sold"]) if "units_sold" in row and pd.notna(row["units_sold"]) else 0,
        ])

    for r in range(2, len(store_kpis) + 2):
        for c in range(1, 9):
            cell = ws_store.cell(row=r, column=c)
            cell.font = FONT_NORMAL
            cell.border = BORDER_CELL
            if c in (3, 4, 5):
                cell.number_format = "₹#,##0.00"
                cell.alignment = Alignment(horizontal="right", vertical="center")
            elif c in (6, 7):
                cell.number_format = "0.0%"
                cell.alignment = Alignment(horizontal="right", vertical="center")
            elif c == 8:
                cell.number_format = "#,##0"
                cell.alignment = Alignment(horizontal="right", vertical="center")
            elif c == 2:
                cell.alignment = Alignment(horizontal="center", vertical="center")

    _add_excel_table(ws_store, "tbl_store_perf", len(store_kpis) + 1, 8)
    if not store_kpis.empty:
        max_sr = len(store_kpis) + 1
        ws_store.conditional_formatting.add(
            f"C2:C{max_sr}",
            DataBarRule(start_type="min", end_type="max", color=BLUE_ACCENT),
        )
        ws_store.conditional_formatting.add(
            f"G2:G{max_sr}",
            CellIsRule(operator="lessThan", formula=["0"], fill=PatternFill(start_color="FEE2E2", end_color="FEE2E2", fill_type="solid"), font=Font(color=CRIMSON, bold=True)),
        )
        ws_store.conditional_formatting.add(
            f"G2:G{max_sr}",
            CellIsRule(operator="greaterThan", formula=["0"], fill=PatternFill(start_color="DCFCE7", end_color="DCFCE7", fill_type="solid"), font=Font(color=EMERALD, bold=True)),
        )
    _auto_fit_columns(ws_store)

    # ------------------------------------------------------------------
    # TAB 5: CATEGORY PERFORMANCE (Excel Table + Chart)
    # ------------------------------------------------------------------
    ws_cat = wb.create_sheet(title="Category Performance")
    ws_cat.freeze_panes = "A2"
    headers_cat = ["Category", "Revenue (INR)", "Cost (INR)", "Profit (INR)", "Margin %", "Units Sold", "Revenue Share %"]
    ws_cat.append(headers_cat)

    for cell in ws_cat[1]:
        cell.font = FONT_HEADER
        cell.fill = FILL_NAVY
        cell.alignment = Alignment(horizontal="center", vertical="center")
        cell.border = BORDER_CELL
    ws_cat.row_dimensions[1].height = 24

    if categories_list and not raw_df.empty:
        cat_grp = raw_df.groupby("category", as_index=False).agg(
            revenue=("revenue", "sum"),
            cost=("cost", "sum"),
            units_sold=("units_sold", "sum"),
        ).sort_values("revenue", ascending=False)
        cat_max_r = len(cat_grp) + 1
        for idx, (_, row) in enumerate(cat_grp.iterrows(), start=2):
            ws_cat.append([
                str(row["category"]),
                round(float(row["revenue"]), 2),
                round(float(row["cost"]), 2),
                f"=B{idx}-C{idx}",
                f"=IF(B{idx}>0,D{idx}/B{idx},0)",
                int(row["units_sold"]),
                f"=IF(SUM($B$2:$B${cat_max_r})>0,B{idx}/SUM($B$2:$B${cat_max_r}),0)",
            ])
        for r in range(2, cat_max_r + 1):
            for c in range(1, 8):
                cell = ws_cat.cell(row=r, column=c)
                cell.font = FONT_NORMAL
                cell.border = BORDER_CELL
                if c in (2, 3, 4):
                    cell.number_format = "₹#,##0.00"
                    cell.alignment = Alignment(horizontal="right", vertical="center")
                elif c in (5, 7):
                    cell.number_format = "0.0%"
                    cell.alignment = Alignment(horizontal="right", vertical="center")
                elif c == 6:
                    cell.number_format = "#,##0"
                    cell.alignment = Alignment(horizontal="right", vertical="center")

        _add_excel_table(ws_cat, "tbl_category_perf", cat_max_r, 7)

        c_cat_bar = BarChart()
        c_cat_bar.type = "col"
        c_cat_bar.title = "Revenue & Profit by Product Category (INR)"
        c_cat_bar.width = 17
        c_cat_bar.height = 11
        c_cat_bar.legend.position = "b"
        c_cat_bar.add_data(Reference(ws_cat, min_col=2, max_col=2, min_row=1, max_row=cat_max_r), titles_from_data=True)
        c_cat_bar.add_data(Reference(ws_cat, min_col=4, max_col=4, min_row=1, max_row=cat_max_r), titles_from_data=True)
        c_cat_bar.set_categories(Reference(ws_cat, min_col=1, min_row=2, max_row=cat_max_r))
        _style_series(c_cat_bar, [BLUE_ACCENT, EMERALD])
        ws_cat.add_chart(c_cat_bar, "I2")

    _auto_fit_columns(ws_cat)

    # ------------------------------------------------------------------
    # TAB 6: ANOMALY LOG (Excel Table + Severity Coding)
    # ------------------------------------------------------------------
    ws_anom = wb.create_sheet(title="Anomaly Log")
    ws_anom.freeze_panes = "A2"
    headers_anom = ["Store", "Week", "Anomaly Classification", "Severity", "Metric Deviation & Diagnosis", "Recommended Action"]
    ws_anom.append(headers_anom)

    for cell in ws_anom[1]:
        cell.font = FONT_HEADER
        cell.fill = FILL_NAVY_MED
        cell.alignment = Alignment(horizontal="center", vertical="center")
        cell.border = BORDER_CELL
    ws_anom.row_dimensions[1].height = 24

    red_fill = PatternFill(start_color="FDE8E8", end_color="FDE8E8", fill_type="solid")
    green_fill = PatternFill(start_color="DEF7EC", end_color="DEF7EC", fill_type="solid")
    orange_fill = PatternFill(start_color="FEF3C7", end_color="FEF3C7", fill_type="solid")
    purple_fill = PatternFill(start_color="F3E8FF", end_color="F3E8FF", fill_type="solid")

    for anom in anomalies:
        ws_anom.append([
            anom.get("store", ""),
            f"Week {anom.get('week', '')}",
            anom.get("type", ""),
            anom.get("severity", "INFO"),
            anom.get("detail", ""),
            anom.get("action", "Conduct store-level operational review."),
        ])
        current_row = ws_anom.max_row
        anom_type = str(anom.get("type", "")).upper()
        row_fill = None
        if "DROP" in anom_type:
            row_fill = red_fill
        elif "RECOVERY" in anom_type:
            row_fill = green_fill
        elif "SPIKE" in anom_type:
            row_fill = orange_fill
        elif "UNDERPERFORM" in anom_type or "MARGIN" in anom_type:
            row_fill = purple_fill

        ws_anom.row_dimensions[current_row].height = 30
        for c in range(1, 7):
            cell = ws_anom.cell(row=current_row, column=c)
            cell.font = FONT_NORMAL
            cell.border = BORDER_CELL
            cell.alignment = Alignment(
                horizontal="center" if c in (2, 4) else "left",
                vertical="center",
                wrap_text=(c in (5, 6)),
            )
            if row_fill:
                cell.fill = row_fill

    if anomalies:
        _add_excel_table(ws_anom, "tbl_anomalies", len(anomalies) + 1, 6, style_name="TableStyleMedium4")
    _auto_fit_columns(ws_anom, min_width=14, max_width=52)

    # ------------------------------------------------------------------
    # TAB 7: RAW DATA (Filterable Excel Table)
    # ------------------------------------------------------------------
    ws_raw = wb.create_sheet(title="Raw Data")
    ws_raw.freeze_panes = "A2"
    if not raw_df.empty:
        ws_raw.append(list(raw_df.columns))
        for cell in ws_raw[1]:
            cell.font = FONT_HEADER
            cell.fill = FILL_NAVY
            cell.alignment = Alignment(horizontal="center", vertical="center")
            cell.border = BORDER_CELL
        ws_raw.row_dimensions[1].height = 24

        for row_tuple in raw_df.itertuples(index=False):
            ws_raw.append(list(row_tuple))

        _add_excel_table(ws_raw, "tbl_raw_data", len(raw_df) + 1, len(raw_df.columns))
        _auto_fit_columns(ws_raw, min_width=12, max_width=32)

    # ------------------------------------------------------------------
    # HIDDEN ENGINE TAB: DASHBOARD MODEL (Dynamic SUMIFS powering Tab 1)
    # ------------------------------------------------------------------
    ws_model = wb.create_sheet(title="Dashboard Model")
    ws_model.sheet_state = "hidden"

    ws_model["A1"] = "StoreOptions"
    ws_model["A2"] = "All Stores"
    for i, s in enumerate(stores_list, start=3):
        ws_model.cell(row=i, column=1, value=s)
    store_dv_end = max(2, len(stores_list) + 2)

    ws_model["B1"] = "WeekOptions"
    ws_model["B2"] = "All Weeks"
    for i, w in enumerate(weeks_list, start=3):
        ws_model.cell(row=i, column=2, value=f"Week {w}")
    week_dv_end = max(2, len(weeks_list) + 2)

    dv_store = DataValidation(type="list", formula1=f"='Dashboard Model'!$A$2:$A${store_dv_end}", allow_blank=False)
    ws_dash.add_data_validation(dv_store)
    dv_store.add("C5")

    dv_week = DataValidation(type="list", formula1=f"='Dashboard Model'!$B$2:$B${week_dv_end}", allow_blank=False)
    ws_dash.add_data_validation(dv_week)
    dv_week.add("H5")

    # Model Table 1: Weekly Revenue & Profit filtered by Store ($C$5)
    ws_model["D1"] = "Week"
    ws_model["E1"] = "Revenue (INR)"
    ws_model["F1"] = "Profit (INR)"
    for idx, w in enumerate(weeks_list, start=2):
        ws_model.cell(row=idx, column=4, value=f"Week {w}")
        ws_model.cell(
            row=idx, column=5,
            value=f"=SUMIFS('Store Performance'!$C$2:$C${store_rows},'Store Performance'!$A$2:$A${store_rows},IF('Executive Dashboard'!$C$5=\"All Stores\",\"*\",'Executive Dashboard'!$C$5),'Store Performance'!$B$2:$B${store_rows},D{idx})"
        )
        ws_model.cell(
            row=idx, column=6,
            value=f"=SUMIFS('Store Performance'!$E$2:$E${store_rows},'Store Performance'!$A$2:$A${store_rows},IF('Executive Dashboard'!$C$5=\"All Stores\",\"*\",'Executive Dashboard'!$C$5),'Store Performance'!$B$2:$B${store_rows},D{idx})"
        )
    m_wk_end = max(2, len(weeks_list) + 1)

    # Model Table 2: Store Revenue, Profit, Margin %, Units filtered by Week ($H$5)
    ws_model["H1"] = "Store"
    ws_model["I1"] = "Revenue (INR)"
    ws_model["J1"] = "Profit (INR)"
    ws_model["K1"] = "Margin %"
    ws_model["L1"] = "Units Sold"
    for idx, s in enumerate(stores_list, start=2):
        ws_model.cell(row=idx, column=8, value=s)
        ws_model.cell(
            row=idx, column=9,
            value=f"=SUMIFS('Store Performance'!$C$2:$C${store_rows},'Store Performance'!$A$2:$A${store_rows},H{idx},'Store Performance'!$B$2:$B${store_rows},IF('Executive Dashboard'!$H$5=\"All Weeks\",\"*\",'Executive Dashboard'!$H$5))"
        )
        ws_model.cell(
            row=idx, column=10,
            value=f"=SUMIFS('Store Performance'!$E$2:$E${store_rows},'Store Performance'!$A$2:$A${store_rows},H{idx},'Store Performance'!$B$2:$B${store_rows},IF('Executive Dashboard'!$H$5=\"All Weeks\",\"*\",'Executive Dashboard'!$H$5))"
        )
        ws_model.cell(row=idx, column=11, value=f"=IF(I{idx}>0,J{idx}/I{idx},0)")
        ws_model.cell(
            row=idx, column=12,
            value=f"=SUMIFS('Store Performance'!$H$2:$H${store_rows},'Store Performance'!$A$2:$A${store_rows},H{idx},'Store Performance'!$B$2:$B${store_rows},IF('Executive Dashboard'!$H$5=\"All Weeks\",\"*\",'Executive Dashboard'!$H$5))"
        )
    m_st_end = max(2, len(stores_list) + 1)

    # Model Table 3: Category Revenue filtered by Store ($C$5) & Week ($H$5)
    ws_model["N1"] = "Category"
    ws_model["O1"] = "Revenue (INR)"
    raw_cat_col = get_column_letter(raw_cols.index("category") + 1) if "category" in raw_cols else "E"
    raw_rev_col = get_column_letter(raw_cols.index("revenue") + 1) if "revenue" in raw_cols else "F"
    for idx, cat in enumerate(categories_list, start=2):
        ws_model.cell(row=idx, column=14, value=cat)
        ws_model.cell(
            row=idx, column=15,
            value=(
                f"=SUMIFS('Raw Data'!${raw_rev_col}$2:${raw_rev_col}${raw_rows},"
                f"'Raw Data'!${raw_cat_col}$2:${raw_cat_col}${raw_rows},N{idx},"
                f"'Raw Data'!${raw_store_col}$2:${raw_store_col}${raw_rows},IF('Executive Dashboard'!$C$5=\"All Stores\",\"*\",'Executive Dashboard'!$C$5),"
                f"'Raw Data'!${raw_week_col}$2:${raw_week_col}${raw_rows},IF('Executive Dashboard'!$H$5=\"All Weeks\",\">0\",VALUE(SUBSTITUTE('Executive Dashboard'!$H$5,\"Week \",\"\"))))"
            ),
        )
    m_cat_end = max(2, len(categories_list) + 1)

    # ------------------------------------------------------------------
    # ADD 4 STYLED CHARTS TO TAB 1: EXECUTIVE DASHBOARD
    # ------------------------------------------------------------------
    if weeks_list:
        dash_c1 = BarChart()
        dash_c1.type = "col"
        dash_c1.grouping = "clustered"
        dash_c1.title = "Weekly Revenue & Profit Trend (Filtered by Store)"
        dash_c1.y_axis.title = "INR"
        dash_c1.width = 18.5
        dash_c1.height = 10.0
        dash_c1.legend.position = "b"
        dash_c1.add_data(Reference(ws_model, min_col=5, max_col=6, min_row=1, max_row=m_wk_end), titles_from_data=True)
        dash_c1.set_categories(Reference(ws_model, min_col=4, min_row=2, max_row=m_wk_end))
        _style_series(dash_c1, [BLUE_ACCENT, EMERALD])
        ws_dash.add_chart(dash_c1, "B12")

    if stores_list:
        dash_c2 = BarChart()
        dash_c2.type = "bar"
        dash_c2.title = "Store Revenue Comparison (Filtered by Week)"
        dash_c2.x_axis.title = "Revenue (INR)"
        dash_c2.width = 18.5
        dash_c2.height = 10.0
        dash_c2.legend = None
        dash_c2.dataLabels = DataLabelList()
        dash_c2.dataLabels.showVal = True
        dash_c2.add_data(Reference(ws_model, min_col=9, max_col=9, min_row=1, max_row=m_st_end), titles_from_data=True)
        dash_c2.set_categories(Reference(ws_model, min_col=8, min_row=2, max_row=m_st_end))
        _style_series(dash_c2, [INDIGO_ACCENT])
        ws_dash.add_chart(dash_c2, "I12")

        dash_c4 = BarChart()
        dash_c4.type = "col"
        dash_c4.title = "Store Gross Margin % (Filtered by Week)"
        dash_c4.y_axis.title = "Margin %"
        dash_c4.width = 18.5
        dash_c4.height = 10.0
        dash_c4.legend = None
        dash_c4.dataLabels = DataLabelList()
        dash_c4.dataLabels.showVal = True
        dash_c4.add_data(Reference(ws_model, min_col=11, max_col=11, min_row=1, max_row=m_st_end), titles_from_data=True)
        dash_c4.set_categories(Reference(ws_model, min_col=8, min_row=2, max_row=m_st_end))
        _style_series(dash_c4, [CYAN_ACCENT])
        ws_dash.add_chart(dash_c4, "I30")

    if categories_list:
        dash_c3 = DoughnutChart()
        dash_c3.holeSize = 55
        dash_c3.title = "Category Revenue Mix (Filtered by Store & Week)"
        dash_c3.width = 18.5
        dash_c3.height = 10.0
        dash_c3.legend.position = "b"
        dash_c3.dataLabels = DataLabelList()
        dash_c3.dataLabels.showPercent = True
        dash_c3.add_data(Reference(ws_model, min_col=15, max_col=15, min_row=1, max_row=m_cat_end), titles_from_data=True)
        dash_c3.set_categories(Reference(ws_model, min_col=14, min_row=2, max_row=m_cat_end))
        ws_dash.add_chart(dash_c3, "B30")

    # ------------------------------------------------------------------
    # EXECUTIVE TABLES ON TAB 1 (Rows 49+: Store Leaderboard & Alerts)
    # ------------------------------------------------------------------
    ws_dash.row_dimensions[49].height = 22
    ws_dash.merge_cells("B49:G49")
    ws_dash["B49"] = "STORE PERFORMANCE LEADERBOARD (LIVE BY WEEK FILTER)"
    ws_dash["B49"].font = FONT_SECTION
    ws_dash["B49"].alignment = Alignment(horizontal="left", vertical="center")

    ws_dash.merge_cells("I49:N49")
    ws_dash["I49"] = "CRITICAL ANOMALY HIGHLIGHTS"
    ws_dash["I49"].font = FONT_SECTION
    ws_dash["I49"].alignment = Alignment(horizontal="left", vertical="center")

    lb_headers = ["Store", "Revenue (INR)", "Profit (INR)", "Margin %", "Units", "Status"]
    ws_dash.row_dimensions[50].height = 22
    for offset, h in enumerate(lb_headers):
        cell = ws_dash.cell(row=50, column=2 + offset, value=h)
        cell.font = FONT_HEADER
        cell.fill = FILL_NAVY
        cell.alignment = Alignment(horizontal="center", vertical="center")
        cell.border = BORDER_CELL

    for i in range(len(stores_list)):
        r_dash = 51 + i
        r_mod = 2 + i
        ws_dash.row_dimensions[r_dash].height = 20
        ws_dash.cell(row=r_dash, column=2, value=f"='Dashboard Model'!H{r_mod}").alignment = Alignment(horizontal="left", vertical="center")
        c_rev = ws_dash.cell(row=r_dash, column=3, value=f"='Dashboard Model'!I{r_mod}")
        c_rev.number_format = "₹#,##0"
        c_rev.alignment = Alignment(horizontal="right", vertical="center")
        c_prf = ws_dash.cell(row=r_dash, column=4, value=f"='Dashboard Model'!J{r_mod}")
        c_prf.number_format = "₹#,##0"
        c_prf.alignment = Alignment(horizontal="right", vertical="center")
        c_mgn = ws_dash.cell(row=r_dash, column=5, value=f"='Dashboard Model'!K{r_mod}")
        c_mgn.number_format = "0.0%"
        c_mgn.alignment = Alignment(horizontal="right", vertical="center")
        c_unt = ws_dash.cell(row=r_dash, column=6, value=f"='Dashboard Model'!L{r_mod}")
        c_unt.number_format = "#,##0"
        c_unt.alignment = Alignment(horizontal="right", vertical="center")
        c_sts = ws_dash.cell(row=r_dash, column=7, value=f'=IF(E{r_dash}>=0.38,"Healthy","Watchlist")')
        c_sts.alignment = Alignment(horizontal="center", vertical="center")

        for col_i in range(2, 8):
            cell = ws_dash.cell(row=r_dash, column=col_i)
            cell.font = FONT_NORMAL
            cell.fill = FILL_WHITE
            cell.border = BORDER_CELL

    if stores_list:
        ws_dash.conditional_formatting.add(
            f"G51:G{50 + len(stores_list)}",
            CellIsRule(operator="equal", formula=['"Healthy"'], fill=PatternFill(start_color="DCFCE7", end_color="DCFCE7", fill_type="solid"), font=Font(color=EMERALD, bold=True)),
        )
        ws_dash.conditional_formatting.add(
            f"G51:G{50 + len(stores_list)}",
            CellIsRule(operator="equal", formula=['"Watchlist"'], fill=PatternFill(start_color="FEF3C7", end_color="FEF3C7", fill_type="solid"), font=Font(color=AMBER, bold=True)),
        )

    # Anomaly Highlights table (Cols I-N, Rows 50+)
    ah_headers = ["Store", "Week", "Classification", "Severity", "Action Focus"]
    ws_dash.cell(row=50, column=9, value=ah_headers[0])
    ws_dash.cell(row=50, column=10, value=ah_headers[1])
    ws_dash.cell(row=50, column=11, value=ah_headers[2])
    ws_dash.cell(row=50, column=12, value=ah_headers[3])
    ws_dash.merge_cells("M50:N50")
    ws_dash.cell(row=50, column=13, value=ah_headers[4])
    for col_i in range(9, 15):
        cell = ws_dash.cell(row=50, column=col_i)
        cell.font = FONT_HEADER
        cell.fill = FILL_NAVY_MED
        cell.alignment = Alignment(horizontal="center", vertical="center")
        cell.border = BORDER_CELL

    for i, anom in enumerate(anomalies[:6]):
        r_dash = 51 + i
        ws_dash.row_dimensions[r_dash].height = 22
        ws_dash.merge_cells(start_row=r_dash, start_column=13, end_row=r_dash, end_column=14)
        ws_dash.cell(row=r_dash, column=9, value=anom.get("store", ""))
        ws_dash.cell(row=r_dash, column=10, value=f"Week {anom.get('week', '')}").alignment = Alignment(horizontal="center", vertical="center")
        ws_dash.cell(row=r_dash, column=11, value=anom.get("type", ""))
        ws_dash.cell(row=r_dash, column=12, value=anom.get("severity", "INFO")).alignment = Alignment(horizontal="center", vertical="center")
        ws_dash.cell(row=r_dash, column=13, value=anom.get("action", "Review store operations")).alignment = Alignment(horizontal="left", vertical="center", wrap_text=True)
        sev = str(anom.get("severity", "")).upper()
        sev_fill = red_fill if sev == "CRITICAL" else (green_fill if sev == "OPPORTUNITY" else orange_fill)
        for col_i in range(9, 15):
            cell = ws_dash.cell(row=r_dash, column=col_i)
            cell.font = FONT_NORMAL
            cell.fill = sev_fill if col_i == 12 else FILL_WHITE
            cell.border = BORDER_CELL

    # Save workbook
    buffer = io.BytesIO()
    wb.save(buffer)
    buffer.seek(0)

    if isinstance(output_path, str):
        with open(output_path, "wb") as f:
            f.write(buffer.getvalue())
        buffer.seek(0)

    return buffer
