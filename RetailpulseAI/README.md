# 📊 RetailPulse AI — Executive BI Platform & Analytical Agent

[![Python 3.10+](https://img.shields.io/badge/python-3.10+-blue.svg)](https://www.python.org/downloads/)
[![Streamlit](https://img.shields.io/badge/Streamlit-1.36+-FF4B4B.svg)](https://streamlit.io/)
[![OpenPyXL](https://img.shields.io/badge/OpenPyXL-3.1.5-217346.svg)](https://openpyxl.readthedocs.io/)
[![Plotly](https://img.shields.io/badge/Plotly-5.20+-3F4F75.svg)](https://plotly.com/)
[![SQLite](https://img.shields.io/badge/SQLite-Warehouse-003B57.svg)](https://sqlite.org/)

RetailPulse AI is an enterprise autonomous analytical agent that collapses the traditional **4-hour Monday morning retail reporting workflow down to 30 seconds**. It ingests multi-store daily transactional data, deterministically computes financial KPIs, flags statistical and rule-based exceptions, authors a McKinsey-grade executive narrative, and generates boardroom-ready Excel and Power BI deliverables.

---

## ⚡ The Core Problem & Solution

### The Enterprise Retail Problem
In multi-branch retail networks, Monday mornings are consumed by manual reporting latency:
1. Business analysts export transaction dumps into Excel.
2. Manually construct pivot tables and compute Week-over-Week (WoW) growth.
3. Visually highlight outliers (revenue crashes, promotional surges, inventory gaps).
4. Draft Word documents summarizing findings for executive leadership.

**Total Cost:** ~4 hours per analyst weekly (~208 hours/year/analyst), introducing reporting delays, human calculation errors, and payroll waste.

### The RetailPulse AI Solution
1. **Deterministic KPI Engine:** Vectorized Pandas calculations compute revenues, costs, margins, and WoW % in milliseconds without LLM math hallucinations.
2. **Dedicated Anomaly Engine:** Flags critical drops ($\le -35\%$), post-crash recoveries ($\ge +50\%$), and stores running $>50\%$ below chain peer averages.
3. **Executive AI Narrative:** Generates a structured 6-section executive briefing memo quoting strictly verified figures.
4. **Multi-Tab OpenPyXL Report:** Builds a 5-tab styled Excel deliverable with native bar charts and conditional formatting.
5. **Power BI Star Schema:** Generates dimension (`dim_stores.csv`) and fact tables (`fact_weekly_kpis.csv`, `fact_anomalies.csv`) with ready-to-use DAX measures.
6. **SQLite Persistent Data Warehouse:** Relationally persists all ingested transaction records with an interactive SQL console.

---

## 🏛️ High-Level System Architecture

```text
[User via Streamlit UI / CSV Ingestion]
                 │
                 ▼
        [SQLite Database Layer]
        (Persistent relational store: transactions table)
                 │
                 ▼
        [Pandas KPI & Anomaly Engine] ───► [Claude / Gemini API Prompt]
                 │                                  │
        ┌────────┴──────────────┐                   │
        ▼                       ▼                   ▼
  [CSV Data Exports]    [OpenPyXL Engine]    [Markdown Narrative]
  (dim_stores,           (Multi-tab Excel +         │
   fact_kpis,             Native Bar Charts)        │
   fact_anomalies)              │                   │
        │                       └─────────┬─────────┘
        ▼                                 ▼
  [Power BI Dashboard]          [Streamlit UI Display &
  (Interactive visuals,          Interactive Downloads]
   DAX metrics, slicers)
```

---

## 🎨 Professional Obsidian / Fintech UI System

Unlike default Streamlit apps with generic color schemes and standard widgets, RetailPulse AI features a **bespoke enterprise UI**:
- **Palette:** Deep Obsidian `#080C14`, Slate `#0D1526`, Electric Indigo `#6366F1`, Emerald Matrix `#10B981`, Cyber Cyan `#06B6D4`, Crimson `#EF4444`.
- **Typography:** Modern Google Fonts (`Plus Jakarta Sans` for body/headings, `JetBrains Mono` for tabular metrics and code).
- **Segmented Control Tabs:** Pill-based tab bar replacing default Streamlit underline tabs.
- **Glassmorphic KPI Cards:** Gradient accent borders, delta indicators, and hover micro-animations.
- **Bespoke Plotly Visualizations:** Dark theme dual-axis charts with glowing neon traces, annotated anomaly markers, and custom tooltips.

---

## 🚀 Getting Started

### 1. Installation

```powershell
# Clone or navigate to the repository
cd d:\RetailpulseAI

# Activate virtual environment
.\.venv\Scripts\Activate.ps1

# Install dependencies
python -m pip install -r requirements.txt
```

### 2. Launch the Application

```powershell
python -m streamlit run app.py
```

Open your browser at `http://localhost:8501`.

---

## 📁 Project Directory Layout

```text
RetailPulse_AI/
├── .streamlit/
│   └── config.toml           # Modern dark luxury base theme
├── data/
│   ├── sample_retail_data.csv# Seeded 1,120 benchmark transaction records
│   └── retailpulse.db        # SQLite persistent data warehouse
├── utils/
│   ├── styles.py             # Bespoke CSS design system & typography
│   ├── data_loader.py        # Module 1: Synthetic data simulator & ingestion
│   ├── db.py                 # SQLite persistent DW layer & SQL engine
│   ├── kpi_calculator.py     # Module 2: Vectorized KPI calculation engine
│   ├── anomaly_detector.py   # Module 3: Rule & statistical anomaly detector
│   ├── ai_engine.py          # Module 4: Executive narrative synthesis (Gemini/Claude/Deterministic)
│   ├── report_generator.py   # Module 5: OpenPyXL 5-tab Excel report generator
│   ├── chart_builder.py      # Bespoke dark Plotly interactive charts
│   └── powerbi_exporter.py   # Power BI Star Schema package & DAX formulas
├── src/                      # Backward-compatible package aliases
│   ├── generator.py
│   ├── kpi_engine.py
│   ├── anomaly.py
│   ├── reporter.py
│   ├── excel_writer.py
│   └── db.py
├── requirements.txt          # Production dependencies
└── app.py                    # Main unified Streamlit application
```

---

## 📊 Planted Benchmark Anomalies (Validation Guide)

The benchmark generator plants specific intentional anomalies across 5 flagship stores over 8 trading weeks:
1. **Bangalore MG Rd (Week 6):** Critical crash ($\approx -63.7\%$ WoW drop) caused by regional warehouse supply stock-out.
2. **Bangalore MG Rd (Week 7):** Massive recovery rebound ($\approx +184\%$ to $+700\%$ WoW) absorbing pent-up demand.
3. **Mumbai Central (Week 8):** Revenue surge ($\approx +76.7\%$ WoW) triggered by flash promotional footfall.
4. **Pune FC Road (Weeks 7–8):** Chronic underperformance ($>50\%$ below weekly chain average) with margin contraction down to $14\text{–}18\%$.

---

## 💡 Placement & Technical Interview Highlights

- **Why separate math from LLMs?** LLMs are autoregressive token predictors, prone to math hallucination. Pandas deterministically calculates metrics in milliseconds, freeing the LLM exclusively for semantic executive synthesis.
- **Star Schema in Power BI:** Connects `dim_stores[store] (1)` to `fact_weekly_kpis[store] (*)` and `fact_anomalies[store] (*)`.
- **Zero-Latency Fallback:** Operates 100% reliably out of the box even when external API keys are unavailable.
