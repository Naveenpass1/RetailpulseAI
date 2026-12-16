# RetailpulseAI

# 📊 RetailPulse AI --- Executive BI Platform & Analytical Agent

[![Python
3.10+](https://img.shields.io/badge/python-3.10+-blue.svg)](https://www.python.org/downloads/)
[![Streamlit](https://img.shields.io/badge/Streamlit-1.36+-FF4B4B.svg)](https://streamlit.io/)
[![OpenPyXL](https://img.shields.io/badge/OpenPyXL-3.1.5-217346.svg)](https://openpyxl.readthedocs.io/)
[![Plotly](https://img.shields.io/badge/Plotly-5.20+-3F4F75.svg)](https://plotly.com/)
[![SQLite](https://img.shields.io/badge/SQLite-Warehouse-003B57.svg)](https://sqlite.org/)

RetailPulse AI is an AI-powered business intelligence platform designed
to automate retail performance analysis and executive reporting. It
ingests multi-store transaction data, calculates key financial KPIs,
identifies rule-based anomalies, generates executive summaries, and
prepares Excel and Power BI-ready data exports.

The project demonstrates how a deterministic analytics pipeline can
handle calculations while an AI model supports the interpretation and
communication of verified results. In the benchmark workflow, the goal
is to reduce a reporting process that can take approximately **4 hours
to around 30 seconds**.

------------------------------------------------------------------------

## ⚡ The Problem & Solution

### The retail reporting problem

In multi-store retail businesses, analysts may spend significant time
preparing recurring performance reports:

1.  Export transaction data from different stores.
2.  Clean and organize the data in Excel.
3.  Build pivot tables and calculate week-over-week (WoW) performance.
4.  Compare store results and identify unusual changes.
5.  Prepare a written summary for business leaders.

This manual workflow can take approximately **4 hours per week**, or
**208 hours per year per analyst**, based on the project's benchmark
scenario. It can also delay decision-making and introduce manual errors.

### How RetailPulse AI helps

1.  **KPI calculation:** Uses Pandas to calculate revenue, costs,
    profit, margins, and WoW changes.
2.  **Anomaly detection:** Applies configured rules to flag sharp
    revenue drops, recoveries, and stores performing significantly below
    the chain average.
3.  **AI-generated executive summary:** Uses an AI provider such as
    Claude or Gemini, when configured, to turn calculated results into a
    structured business narrative.
4.  **Excel reporting:** Creates a formatted multi-sheet workbook with
    charts and conditional formatting.
5.  **Power BI exports:** Produces dimension and fact-table CSV files,
    along with example DAX measures, for further analysis in Power BI.
6.  **SQLite storage:** Stores ingested transaction records in a local
    relational database and provides an SQL console for querying the
    data.

------------------------------------------------------------------------

## 🏛️ System Architecture

``` text
          [Streamlit UI / CSV Upload]
                      |
                      v
             [SQLite Database]
          (Persistent transactions)
                      |
                      v
          [Pandas KPI & Anomaly Engine]
                      |
          +-----------+------------+
          |           |            |
          v           v            v
    [Power BI     [Excel Report] [AI Narrative]
     CSV Exports] [OpenPyXL]     [Claude/Gemini/
          |           |          Deterministic]
          |           +------------+
          |                        |
          v                        v
    [Power BI Dashboard]   [Streamlit Results
     (Visuals, slicers,      & Downloads]
      DAX measures)
```

The analytics engine calculates numerical results before the AI
narrative step. This separation keeps KPI calculations deterministic and
makes the AI component responsible for summarizing and explaining
supplied results rather than independently calculating business metrics.

------------------------------------------------------------------------

## 🎨 User Interface & Design

RetailPulse AI uses a dark, fintech-inspired interface intended to make
key performance indicators and anomaly alerts easy to scan.

-   **Background:** Deep Obsidian `#080C14` and Slate `#0D1526`
-   **Accent colors:** Electric Indigo `#6366F1`, Emerald `#10B981`,
    Cyber Cyan `#06B6D4`, and Crimson `#EF4444`
-   **Typography:** Plus Jakarta Sans for interface text and JetBrains
    Mono for tabular metrics and code
-   **KPI cards:** High-contrast metric cards with delta indicators
-   **Navigation:** Segmented, pill-style navigation
-   **Charts:** Interactive Plotly charts with anomaly markers and
    custom tooltips

------------------------------------------------------------------------

## 🚀 Getting Started

### Prerequisites

-   Python 3.10 or later
-   pip
-   Git
-   An AI provider API key only if you want to use the external AI
    narrative option

### 1. Clone the repository

``` bash
git clone <YOUR_GITHUB_REPOSITORY_URL>
cd RetailPulse_AI
```

### 2. Create and activate a virtual environment

**Windows PowerShell**

``` powershell
python -m venv .venv
.\\.venv\\Scripts\\Activate.ps1
```

**macOS / Linux**

``` bash
python3 -m venv .venv
source .venv/bin/activate
```

### 3. Install dependencies

``` bash
python -m pip install --upgrade pip
pip install -r requirements.txt
```

### 4. Configure API credentials (optional)

If you use Claude or Gemini for AI-generated narratives, add the
required API key using Streamlit secrets or environment variables,
according to your application's configuration.

For Streamlit secrets, create `.streamlit/secrets.toml` locally and add
the provider key expected by your code. Do not commit API keys,
passwords, or other secrets to GitHub.

### 5. Run the application

``` bash
streamlit run app.py
```

Open the local URL shown in the terminal, usually
`http://localhost:8501`.

------------------------------------------------------------------------

## 📁 Project Structure

``` text
RetailPulse_AI/
├── .streamlit/
│   └── config.toml              # Streamlit theme configuration
├── data/
│   ├── sample_retail_data.csv   # Sample benchmark transactions
│   └── retailpulse.db           # Local SQLite database (if included/generated)
├── utils/
│   ├── styles.py                # Custom CSS and typography
│   ├── data_loader.py           # Sample data generation and ingestion
│   ├── db.py                    # SQLite database and SQL utilities
│   ├── kpi_calculator.py        # KPI calculation engine
│   ├── anomaly_detector.py      # Rule-based anomaly detection
│   ├── ai_engine.py             # AI/deterministic narrative generation
│   ├── report_generator.py     # Excel report generation
│   ├── chart_builder.py         # Plotly visualizations
│   └── powerbi_exporter.py      # Power BI data exports and DAX measures
├── src/                         # Backward-compatible package aliases
│   ├── generator.py
│   ├── kpi_engine.py
│   ├── anomaly.py
│   ├── reporter.py
│   ├── excel_writer.py
│   └── db.py
├── requirements.txt             # Python dependencies
└── app.py                       # Streamlit application entry point
```

*Update this structure if the files committed to your repository
differ.*

------------------------------------------------------------------------

## 📊 Benchmark Data & Anomaly Scenarios

The sample benchmark dataset represents **5 stores across 8 trading
weeks** and includes intentionally introduced scenarios for testing the
anomaly detection workflow.

  ------------------------------------------------------------------------
  Store             Period            Scenario           Benchmark
                                                         observation
  ----------------- ----------------- ------------------ -----------------
  Bangalore MG Road Week 6            Revenue drop       Approximately
                                                         63.7% WoW decline

  Bangalore MG Road Week 7            Recovery           Strong rebound
                                                         after the
                                                         previous week's
                                                         decline

  Mumbai Central    Week 8            Revenue spike      Approximately
                                                         76.7% WoW
                                                         increase

  Pune FC Road      Weeks 7--8        Underperformance   Revenue more than
                                                         50% below the
                                                         weekly chain
                                                         average
  ------------------------------------------------------------------------

These are benchmark scenarios in generated sample data, not findings
from a real retailer. Suggested explanations, such as supply issues or
promotional activity, should be treated as hypotheses for further
investigation unless supported by additional business data.

------------------------------------------------------------------------

## 📈 Outputs

Depending on the enabled application modules, RetailPulse AI can
provide:

-   **Executive KPI view:** Revenue, cost, profit, margin, and WoW
    performance.
-   **Store performance analysis:** Comparisons across stores and
    reporting periods.
-   **Anomaly alerts:** Configured alerts for large changes and
    underperformance.
-   **AI executive narrative:** A structured summary of key findings and
    suggested follow-up actions.
-   **Excel report:** A formatted workbook with multiple sheets, charts,
    and conditional formatting.
-   **Power BI data package:** CSV fact and dimension tables, plus DAX
    measure examples.
-   **SQL access:** An interactive console for querying records stored
    in SQLite.

------------------------------------------------------------------------

## 💡 Technical Highlights

### Why separate KPI calculations from AI-generated text?

Financial metrics should be calculated using reproducible code rather
than relying on a language model to perform arithmetic. RetailPulse AI
uses Pandas for KPI calculations and passes the resulting figures to the
AI narrative component for summarization. This separation improves
traceability and reduces the risk of incorrect calculations appearing in
the report.

### Power BI star-schema exports

The export module prepares data in a dimensional format:

-   `dim_stores.csv` --- store dimension
-   `fact_weekly_kpis.csv` --- weekly KPI facts
-   `fact_anomalies.csv` --- detected anomaly records

A typical relationship design connects `dim_stores[store]` to the
corresponding `store` field in each fact table, using a one-to-many
relationship from the dimension table.

### AI provider fallback

The narrative module is designed to support external AI providers and a
deterministic fallback, depending on the application's configuration.
This allows the application to produce a report without an external API
when the fallback is enabled.

------------------------------------------------------------------------

## 🧰 Technology Stack

  Technology            Purpose
  --------------------- --------------------------------------
  Python                Core application logic
  Streamlit             Interactive web application
  Pandas                Data processing and KPI calculations
  Plotly                Interactive charts
  OpenPyXL              Excel workbook generation
  SQLite                Local relational data storage
  Claude / Gemini API   AI-assisted executive narrative
  Power BI              Business intelligence visualization

------------------------------------------------------------------------

## 🔮 Future Enhancements

-   Connect to a live retail database or point-of-sale system.
-   Add user authentication and role-based access.
-   Support scheduled report generation and email delivery.
-   Add configurable anomaly thresholds by store or product category.
-   Add inventory, returns, and promotion analysis.
-   Deploy the application to a cloud hosting platform.
-   Add automated tests and data-quality checks.

------------------------------------------------------------------------

## ⚠️ Notes

-   The included benchmark data is synthetic and intended for
    demonstration and testing.
-   Reported time savings are based on the project's benchmark workflow,
    not a measured production deployment.
-   AI-generated explanations and recommendations should be reviewed by
    a human analyst before business decisions are made.
-   Do not upload real customer data or API credentials to a public
    repository.

------------------------------------------------------------------------


