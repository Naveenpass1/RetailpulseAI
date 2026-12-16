"""
Theme & Visual Design System for RetailPulse AI
Derived from the Modern Executive CRM.io UI Dashboard:
- Deep Midnight Navy Sidebar: #0F172A (with #1E293B border & subtle dark glow)
- Active Nav Pill: #2563EB (Royal Electric Blue)
- Brand Accent: #FF5C38 (Warm Vibrant Coral / Tangerine)
- Canvas Background: #F8FAFC (Soft Crisp Light Slate)
- Card Surfaces: #FFFFFF with subtle #E2E8F0 borders and smooth elevation
- Typography: Plus Jakarta Sans / JetBrains Mono
- Circular Icon Badges: #E0F2FE (Soft Sky Blue) with #0284C7 / #0EA5E9 icons
- Trend Accents: #10B981 (Emerald Green) & #EF4444 (Rose Red)
"""

CUSTOM_CSS = """
<style>
/* -------------------------------------------------------------
   GOOGLE FONTS & BASE TYPOGRAPHY (Inter & JetBrains Mono)
------------------------------------------------------------- */
@import url('https://fonts.googleapis.com/css2?family=Inter:wght@300;400;500;600;700;800;900&family=JetBrains+Mono:wght@400;500;600;700&display=swap');

html, body {
    font-family: 'Inter', -apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, sans-serif !important;
    letter-spacing: -0.015em;
    -webkit-font-smoothing: antialiased;
    -moz-osx-font-smoothing: grayscale;
}

[class*="css"]:not([data-testid*="Icon"]):not([class*="material-"]):not(.material-symbols-rounded),
[class*="st-"]:not([data-testid*="Icon"]):not([class*="material-"]):not(.material-symbols-rounded):not([class*="stIcon"]) {
    font-family: 'Inter', -apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, sans-serif;
    letter-spacing: -0.015em;
}

/* Material Symbols & Icon Font Protection against font-family override */
[data-testid*="Icon"],
[class*="material-symbols"],
[class*="material-icons"],
.material-symbols-rounded,
.material-symbols-outlined,
.material-icons,
span[class*="stIcon"] {
    font-family: 'Material Symbols Rounded', 'Material Symbols Outlined', 'Material Icons' !important;
}

/* Hide Streamlit default header, toolbar, hamburger menu & footer */
#MainMenu {visibility: hidden;}
footer {visibility: hidden;}
header[data-testid="stHeader"],
[data-testid="stToolbar"],
[data-testid="stDecoration"] {
    display: none !important;
    height: 0 !important;
    min-height: 0 !important;
    visibility: hidden !important;
}

.block-container,
[data-testid="stMainBlockContainer"] {
    padding-top: 0.75rem !important;
    padding-bottom: 2rem !important;
}

/* Completely remove and disable Streamlit sidebar collapse/expand controls */
[data-testid="stSidebarCollapseButton"],
[data-testid="stExpandSidebarButton"],
[data-testid="collapsedControl"],
[data-testid="stSidebarHeader"],
section[data-testid="stSidebar"] [data-testid="stSidebarHeader"],
section[data-testid="stSidebar"] [data-testid="stSidebarCollapseButton"],
section[data-testid="stSidebar"] button[kind="headerNoPadding"],
section[data-testid="stSidebar"] button[kind="header"],
section[data-testid="stSidebar"] button[data-testid*="Collapse"],
section[data-testid="stSidebar"] button[aria-label*="sidebar" i],
section[data-testid="stSidebar"] button[aria-label*="Sidebar" i],
section[data-testid="stSidebar"] [data-testid="stSidebarHeader"] button,
button[data-testid="stSidebarCollapseButton"],
button[data-testid="stExpandSidebarButton"],
button[aria-label="Close sidebar"],
button[aria-label="Open sidebar"],
section[data-testid="stSidebar"]:hover [data-testid="stSidebarCollapseButton"],
section[data-testid="stSidebar"]:hover [data-testid="stSidebarHeader"],
section[data-testid="stSidebar"]:hover button[kind="headerNoPadding"] {
    display: none !important;
    visibility: hidden !important;
    opacity: 0 !important;
    pointer-events: none !important;
    width: 0 !important;
    height: 0 !important;
    max-height: 0 !important;
    margin: 0 !important;
    padding: 0 !important;
    overflow: hidden !important;
    line-height: 0 !important;
    font-size: 0 !important;
}

[data-testid="stSidebarCollapseButton"] *,
[data-testid="stSidebarHeader"] * {
    display: none !important;
    font-size: 0 !important;
    visibility: hidden !important;
    opacity: 0 !important;
    line-height: 0 !important;
    height: 0 !important;
    width: 0 !important;
}

[data-testid="stSidebarHeader"] {
    display: none !important;
    height: 0 !important;
    min-height: 0 !important;
    padding: 0 !important;
    margin: 0 !important;
}

/* Background container styling - Clean Soft Slate Canvas (#F8FAFC) */
.stApp {
    background: #F8FAFC !important;
    color: #0F172A !important;
}

/* Custom Scrollbars */
::-webkit-scrollbar {
    width: 6px;
    height: 6px;
}
::-webkit-scrollbar-track {
    background: #F1F5F9;
}
::-webkit-scrollbar-thumb {
    background: #CBD5E1;
    border-radius: 4px;
}
::-webkit-scrollbar-thumb:hover {
    background: #94A3B8;
}

/* -------------------------------------------------------------
   SIDEBAR: DEEP MIDNIGHT NAVY (#0F172A)
------------------------------------------------------------- */
section[data-testid="stSidebar"] {
    background-color: #0F172A !important;
    border-right: 1px solid #1E293B !important;
    color: #94A3B8 !important;
    position: relative;
    overflow-x: hidden;
}

/* Clean sidebar container without blurry background artefacts */
section[data-testid="stSidebar"]::after {
    display: none !important;
}

section[data-testid="stSidebar"] .stMarkdown,
section[data-testid="stSidebar"] label,
section[data-testid="stSidebar"] p,
section[data-testid="stSidebar"] span {
    color: #94A3B8 !important;
}

section[data-testid="stSidebar"] h1,
section[data-testid="stSidebar"] h2,
section[data-testid="stSidebar"] h3,
section[data-testid="stSidebar"] h4 {
    color: #FFFFFF !important;
    font-weight: 700;
}

/* -------------------------------------------------------------
   PROMPTIQ BRAND, SEARCH & FILTER CHIPS (EXECUTIVE SAAS)
------------------------------------------------------------- */
.promptiq-sidebar-brand {
    display: flex;
    align-items: center;
    gap: 12px;
    padding: 6px 0 16px 0;
    border-bottom: 1px solid rgba(255, 255, 255, 0.08);
    margin-bottom: 14px;
}

.promptiq-brand-title {
    font-size: 1.15rem;
    font-weight: 800;
    letter-spacing: 0.04em;
    color: #FFFFFF;
    line-height: 1.15;
    font-family: 'Inter', sans-serif;
}

.promptiq-brand-title span {
    color: #38BDF8;
    background: rgba(56, 189, 248, 0.14);
    border: 1px solid rgba(56, 189, 248, 0.28);
    padding: 1px 6px;
    border-radius: 4px;
    margin-left: 4px;
    font-size: 0.8rem;
    font-weight: 700;
    letter-spacing: 0.05em;
    vertical-align: middle;
}

.promptiq-brand-subtitle {
    font-size: 0.62rem;
    font-weight: 600;
    letter-spacing: 0.09em;
    color: #64748B;
    text-transform: uppercase;
    margin-top: 3px;
    font-family: 'Inter', sans-serif;
}


/* Sidebar Brand Logo Pill (Legacy Backward Compatibility) */
.crm-sidebar-brand {
    display: flex;
    align-items: center;
    gap: 12px;
    padding: 6px 0 20px 0;
    border-bottom: 1px solid rgba(255, 255, 255, 0.08);
    margin-bottom: 20px;
}

.crm-brand-logo-text {
    font-size: 1.55rem;
    font-weight: 800;
    letter-spacing: -0.03em;
    color: #FF5C38;
}

.crm-brand-logo-text span {
    color: #FFFFFF;
}

.crm-sidebar-active-tab {
    display: flex;
    align-items: center;
    gap: 10px;
    background: #0C2340;
    border: 1px solid #1E3A5F;
    color: #FFFFFF !important;
    padding: 10px 16px;
    border-radius: 8px;
    font-weight: 600;
    font-size: 0.92rem;
    box-shadow: 0 4px 14px rgba(12, 35, 64, 0.35);
    margin-bottom: 18px;
}

.crm-sidebar-section-title {
    font-size: 0.78rem;
    font-weight: 700;
    text-transform: uppercase;
    letter-spacing: 0.06em;
    color: #94A3B8 !important;
    margin: 20px 0 10px 0;
    display: flex;
    align-items: center;
    gap: 8px;
}

.crm-sidebar-section-title::before {
    content: '';
    display: inline-block;
    width: 3px;
    height: 13px;
    background: #0EA5E9;
    border-radius: 2px;
}

.crm-sidebar-nav-item {
    display: flex;
    align-items: center;
    gap: 10px;
    padding: 8px 12px;
    border-radius: 8px;
    color: #94A3B8;
    font-size: 0.84rem;
    font-weight: 500;
    transition: all 0.15s ease;
    cursor: default;
}

.crm-sidebar-nav-item:hover {
    color: #FFFFFF;
    background: rgba(255, 255, 255, 0.06);
}

/* -------------------------------------------------------------
   SIDEBAR BUTTON FORMATTING (UNIFORM HEIGHT, SYMMETRICAL, SLATE ELEVATION)
------------------------------------------------------------- */
section[data-testid="stSidebar"] div[data-testid="stButton"] {
    width: 100% !important;
}

/* Base button uniformity across all sidebar columns */
section[data-testid="stSidebar"] div[data-testid="stButton"] > button {
    width: 100% !important;
    height: 38px !important;
    min-height: 38px !important;
    max-height: 38px !important;
    display: inline-flex !important;
    align-items: center !important;
    justify-content: center !important;
    border-radius: 8px !important;
    font-size: 0.8rem !important;
    font-weight: 600 !important;
    letter-spacing: -0.01em !important;
    padding: 0 10px !important;
    margin: 0 !important;
    white-space: nowrap !important;
    text-overflow: ellipsis !important;
    overflow: hidden !important;
    box-sizing: border-box !important;
    transition: all 0.18s cubic-bezier(0.16, 1, 0.3, 1) !important;
}

/* Secondary Action Buttons (Reset Data, Stream Ingest) */
section[data-testid="stSidebar"] div[data-testid="stButton"] > button:not([kind="primary"]) {
    background: linear-gradient(180deg, #1A273D 0%, #131E31 100%) !important;
    border: 1px solid #2A3F60 !important;
    color: #E2E8F0 !important;
    box-shadow: 0 1px 3px rgba(0, 0, 0, 0.3) !important;
}

section[data-testid="stSidebar"] div[data-testid="stButton"] > button:not([kind="primary"]):hover {
    background: linear-gradient(180deg, #243654 0%, #1A2840 100%) !important;
    border-color: #38BDF8 !important;
    color: #38BDF8 !important;
    box-shadow: 0 3px 10px rgba(56, 189, 248, 0.2) !important;
    transform: translateY(-1px) !important;
}

section[data-testid="stSidebar"] div[data-testid="stButton"] > button:not([kind="primary"]):active {
    transform: translateY(0px) !important;
    background: #0F172A !important;
    box-shadow: inset 0 1px 3px rgba(0, 0, 0, 0.4) !important;
}

/* Primary Action Button (⚡ Run FinOps Analysis) */
section[data-testid="stSidebar"] div[data-testid="stButton"] > button[kind="primary"] {
    height: 44px !important;
    min-height: 44px !important;
    max-height: 44px !important;
    background: linear-gradient(135deg, #0EA5E9 0%, #2563EB 55%, #1D4ED8 100%) !important;
    border: 1px solid rgba(56, 189, 248, 0.6) !important;
    border-radius: 9px !important;
    color: #FFFFFF !important;
    font-size: 0.86rem !important;
    font-weight: 700 !important;
    letter-spacing: 0.02em !important;
    box-shadow: 0 4px 14px rgba(37, 99, 235, 0.4), inset 0 1px 0 rgba(255, 255, 255, 0.25) !important;
}

section[data-testid="stSidebar"] div[data-testid="stButton"] > button[kind="primary"]:hover {
    background: linear-gradient(135deg, #38BDF8 0%, #3B82F6 55%, #2563EB 100%) !important;
    border-color: #93C5FD !important;
    box-shadow: 0 6px 20px rgba(37, 99, 235, 0.6), inset 0 1px 0 rgba(255, 255, 255, 0.35) !important;
    transform: translateY(-1px) !important;
    color: #FFFFFF !important;
}

section[data-testid="stSidebar"] div[data-testid="stButton"] > button[kind="primary"]:active {
    transform: translateY(0px) !important;
    box-shadow: 0 2px 8px rgba(37, 99, 235, 0.35) !important;
}

/* -------------------------------------------------------------
   SIDEBAR INPUTS, RADIO, SELECT & SLIDERS
------------------------------------------------------------- */
section[data-testid="stSidebar"] div[data-baseweb="select"] > div {
    background-color: #111E33 !important;
    border: 1px solid #1E3A5F !important;
    color: #F8FAFC !important;
    border-radius: 8px !important;
    min-height: 38px !important;
    transition: border 0.15s ease !important;
}

section[data-testid="stSidebar"] div[data-baseweb="select"] > div:hover {
    border-color: #38BDF8 !important;
}

section[data-testid="stSidebar"] div[data-baseweb="select"] span {
    color: #F8FAFC !important;
    font-size: 0.82rem !important;
}

section[data-testid="stSidebar"] div[data-baseweb="select"] svg {
    fill: #94A3B8 !important;
}

section[data-testid="stSidebar"] label {
    font-size: 0.85rem !important;
    font-weight: 600 !important;
    color: #CBD5E1 !important;
    margin-bottom: 5px !important;
}

section[data-testid="stSidebar"] input[type="text"],
section[data-testid="stSidebar"] input[type="password"] {
    background-color: #111E33 !important;
    border: 1px solid #1E3A5F !important;
    color: #F8FAFC !important;
    border-radius: 8px !important;
    font-size: 0.86rem !important;
}

section[data-testid="stSidebar"] input[type="text"]:focus,
section[data-testid="stSidebar"] input[type="password"]:focus {
    border-color: #38BDF8 !important;
    box-shadow: 0 0 0 1px #38BDF8 !important;
}

/* Data Source Radio Group - Sleek Horizontal Segmented Rectangle Control */
section[data-testid="stSidebar"] .stRadio > label {
    display: none !important;
}

section[data-testid="stSidebar"] .stRadio div[role="radiogroup"] {
    background-color: #111E33 !important;
    border-radius: 9px !important;
    padding: 3px !important;
    border: 1px solid #1E3A5F !important;
    display: flex !important;
    flex-direction: row !important;
    align-items: center !important;
    justify-content: space-between !important;
    gap: 4px !important;
    margin-bottom: 12px !important;
    width: 100% !important;
    box-sizing: border-box !important;
}

section[data-testid="stSidebar"] .stRadio div[role="radiogroup"] > label {
    flex: 1 1 50% !important;
    width: 50% !important;
    min-width: 0 !important;
    height: 34px !important;
    min-height: 34px !important;
    max-height: 34px !important;
    display: inline-flex !important;
    align-items: center !important;
    justify-content: center !important;
    gap: 6px !important;
    padding: 0 4px !important;
    margin: 0 !important;
    border-radius: 7px !important;
    cursor: pointer !important;
    color: #94A3B8 !important;
    background: transparent !important;
    box-sizing: border-box !important;
    transition: all 0.15s ease !important;
}

section[data-testid="stSidebar"] .stRadio div[role="radiogroup"] > label p,
section[data-testid="stSidebar"] .stRadio div[role="radiogroup"] > label span {
    font-size: 0.78rem !important;
    font-weight: 600 !important;
    color: inherit !important;
    white-space: nowrap !important;
    overflow: hidden !important;
    text-overflow: ellipsis !important;
    line-height: 1 !important;
    margin: 0 !important;
}

/* Active Segment Highlight */
section[data-testid="stSidebar"] .stRadio div[role="radiogroup"] > label:has(input:checked) {
    background: #1E3A5F !important;
    color: #FFFFFF !important;
    border: 1px solid rgba(56, 189, 248, 0.4) !important;
    box-shadow: 0 1px 4px rgba(0, 0, 0, 0.25) !important;
}

section[data-testid="stSidebar"] .stRadio div[role="radiogroup"] > label:has(input:checked) p,
section[data-testid="stSidebar"] .stRadio div[role="radiogroup"] > label:has(input:checked) span {
    color: #FFFFFF !important;
    font-weight: 700 !important;
}

/* Hover on inactive segment */
section[data-testid="stSidebar"] .stRadio div[role="radiogroup"] > label:not(:has(input:checked)):hover {
    background: rgba(30, 58, 95, 0.35) !important;
    color: #E2E8F0 !important;
}

section[data-testid="stSidebar"] .stRadio div[role="radiogroup"] > label:not(:has(input:checked)):hover p,
section[data-testid="stSidebar"] .stRadio div[role="radiogroup"] > label:not(:has(input:checked)):hover span {
    color: #E2E8F0 !important;
}

/* Sliders */
section[data-testid="stSidebar"] .stSlider label {
    font-size: 0.84rem !important;
    font-weight: 600 !important;
    color: #CBD5E1 !important;
    margin-bottom: 4px !important;
}

section[data-testid="stSidebar"] div[data-baseweb="slider"] div[role="slider"] {
    background-color: #38BDF8 !important;
    border: 2px solid #FFFFFF !important;
    box-shadow: 0 0 8px rgba(56, 189, 248, 0.7) !important;
    width: 15px !important;
    height: 15px !important;
}

section[data-testid="stSidebar"] div[data-baseweb="slider"] > div > div {
    background-color: #1E3A5F !important;
}

section[data-testid="stSidebar"] div[data-baseweb="slider"] div[data-testid="stTickBar"] {
    display: none !important;
}

/* Clean hairline divider */
section[data-testid="stSidebar"] hr {
    border: none !important;
    height: 1px !important;
    background: linear-gradient(90deg, transparent 0%, rgba(255, 255, 255, 0.08) 25%, rgba(56, 189, 248, 0.25) 50%, rgba(255, 255, 255, 0.08) 75%, transparent 100%) !important;
    margin: 18px 0 !important;
}

/* -------------------------------------------------------------
   EXECUTIVE TELEMETRY CARD (SIDEBAR BOTTOM)
------------------------------------------------------------- */
.sidebar-telemetry-box {
    background: rgba(15, 28, 48, 0.85);
    border: 1px solid #1E3A5F;
    border-radius: 9px;
    padding: 10px 12px;
    margin-top: 14px;
    display: flex;
    flex-direction: column;
    gap: 7px;
    backdrop-filter: blur(8px);
    box-shadow: 0 2px 8px rgba(0, 0, 0, 0.25);
}

.telemetry-row {
    display: flex;
    justify-content: space-between;
    align-items: center;
    font-size: 0.73rem;
}

.telemetry-lbl {
    color: #94A3B8;
    font-weight: 500;
    display: inline-flex;
    align-items: center;
    gap: 6px;
}

.telemetry-val {
    color: #F1F5F9;
    font-weight: 600;
    font-family: 'JetBrains Mono', monospace;
    font-size: 0.73rem;
}

.latency-highlight {
    color: #10B981;
    font-weight: 700;
}

.status-live-dot {
    width: 6px;
    height: 6px;
    border-radius: 50%;
    background: #10B981;
    box-shadow: 0 0 6px #10B981;
    display: inline-block;
}

/* -------------------------------------------------------------
   PROMPTIQ EXECUTIVE MAIN ADMIN HEADER (STICKY / FIXED ON SCROLL)
------------------------------------------------------------- */
div[data-testid="stElementContainer"]:has(.promptiq-header-row),
div.element-container:has(.promptiq-header-row) {
    position: sticky !important;
    top: 0 !important;
    z-index: 999 !important;
    background: rgba(248, 250, 252, 0.96) !important;
    backdrop-filter: blur(10px);
    -webkit-backdrop-filter: blur(10px);
}

.promptiq-header-row, .crm-header-row {
    display: flex;
    align-items: center;
    justify-content: space-between;
    margin-bottom: 16px;
    padding: 14px 4px 14px 4px;
    border-bottom: 1px solid #E2E8F0;
    background: rgba(248, 250, 252, 0.96);
}

.promptiq-header-left {
    display: flex;
    align-items: center;
    gap: 16px;
}

.promptiq-header-title, .crm-header-title {
    font-size: 1.8rem;
    font-weight: 800;
    color: #0F172A;
    letter-spacing: -0.035em;
    line-height: 1.2;
    margin: 0;
    font-family: 'Inter', -apple-system, sans-serif;
}

.live-status-pill {
    display: inline-flex;
    align-items: center;
    gap: 6px;
    background: #ECFDF5;
    border: 1px solid #A7F3D0;
    color: #059669;
    font-size: 0.68rem;
    font-weight: 700;
    letter-spacing: 0.06em;
    padding: 3px 9px;
    border-radius: 20px;
    vertical-align: middle;
}

.status-pulse-dot {
    width: 6px;
    height: 6px;
    border-radius: 50%;
    background: #10B981;
    box-shadow: 0 0 6px #10B981;
    display: inline-block;
}

.promptiq-header-subtitle {
    font-size: 0.84rem;
    color: #64748B;
    font-weight: 500;
    letter-spacing: -0.01em;
    margin-top: 4px;
}

.promptiq-header-controls, .crm-header-controls {
    display: flex;
    align-items: center;
    gap: 12px;
    padding-top: 4px;
}

.promptiq-bell-btn, .crm-icon-bell {
    width: 38px;
    height: 38px;
    background: #FFFFFF;
    border: 1px solid #E2E8F0;
    border-radius: 8px;
    display: flex;
    align-items: center;
    justify-content: center;
    font-size: 16px;
    color: #475569;
    box-shadow: 0 1px 3px rgba(0, 0, 0, 0.04);
    cursor: pointer;
    transition: all 0.2s ease;
}

.promptiq-bell-btn:hover, .crm-icon-bell:hover {
    border-color: #CBD5E1;
    background: #F8FAFC;
}

.promptiq-admin-pill, .crm-user-profile {
    display: inline-flex;
    align-items: center;
    gap: 8px;
    padding: 7px 14px;
    background: #FFFFFF;
    border: 1px solid #E2E8F0;
    border-radius: 8px;
    box-shadow: 0 1px 3px rgba(0, 0, 0, 0.04);
    font-size: 0.84rem;
    font-weight: 600;
    color: #1E293B;
    cursor: pointer;
    transition: all 0.2s ease;
}

.promptiq-admin-pill:hover, .crm-user-profile:hover {
    border-color: #CBD5E1;
    background: #F8FAFC;
}

.crm-avatar {
    width: 26px;
    height: 26px;
    background: linear-gradient(135deg, #0EA5E9, #10B981);
    border-radius: 6px;
    display: flex;
    align-items: center;
    justify-content: center;
    font-size: 13px;
    color: #FFFFFF;
}

.crm-user-name {
    font-size: 0.84rem;
    font-weight: 600;
    color: #1E293B;
}

.crm-user-chevron {
    font-size: 0.72rem;
    color: #64748B;
    margin-left: 2px;
}

/* -------------------------------------------------------------
   PROMPTIQ EXECUTIVE KPI METRIC CARDS
------------------------------------------------------------- */
.promptiq-kpi-grid, .crm-kpi-grid {
    display: grid;
    grid-template-columns: repeat(auto-fit, minmax(230px, 1fr));
    gap: 16px;
    margin-bottom: 22px;
}

.promptiq-kpi-card, .crm-kpi-card {
    background: #FFFFFF;
    border: 1px solid #E2E8F0;
    border-radius: 12px;
    padding: 18px 20px;
    position: relative;
    box-shadow: 0 1px 3px rgba(15, 23, 42, 0.03);
    transition: all 0.2s ease;
}

.promptiq-kpi-card:hover, .crm-kpi-card:hover {
    transform: translateY(-2px);
    box-shadow: 0 6px 18px rgba(15, 23, 42, 0.06);
    border-color: #CBD5E1;
}

.promptiq-kpi-top, .crm-kpi-top {
    display: flex;
    justify-content: space-between;
    align-items: flex-start;
    margin-bottom: 8px;
}

.promptiq-kpi-label, .crm-kpi-label {
    font-size: 0.88rem;
    font-weight: 700;
    color: #0F172A;
    letter-spacing: -0.015em;
    line-height: 1.2;
}

.promptiq-kpi-subtitle {
    font-size: 0.72rem;
    color: #94A3B8;
    font-weight: 500;
    margin-top: 2px;
    letter-spacing: -0.005em;
}

.promptiq-kpi-icon-badge, .crm-kpi-icon-badge {
    width: 36px;
    height: 36px;
    border-radius: 8px;
    background: #F0F9FF;
    display: flex;
    align-items: center;
    justify-content: center;
    font-size: 16px;
    color: #0284C7;
    flex-shrink: 0;
}

.promptiq-kpi-icon-badge.emerald, .crm-kpi-icon-badge.emerald {
    background: #ECFDF5;
    color: #059669;
}

.promptiq-kpi-icon-badge.amber, .crm-kpi-icon-badge.amber {
    background: #FEF3C7;
    color: #D97706;
}

.promptiq-kpi-icon-badge.rose, .crm-kpi-icon-badge.rose {
    background: #FEE2E2;
    color: #DC2626;
}

.promptiq-kpi-icon-badge.purple, .crm-kpi-icon-badge.purple {
    background: #EDE9FE;
    color: #6D28D9;
}

.promptiq-kpi-value, .crm-kpi-value {
    font-size: 2.15rem;
    font-weight: 800;
    color: #0F172A;
    font-family: 'Inter', -apple-system, sans-serif;
    letter-spacing: -0.035em;
    line-height: 1.15;
    margin-bottom: 10px;
}

.crm-kpi-bottom {
    display: flex;
    align-items: center;
    gap: 8px;
    font-size: 0.82rem;
    font-weight: 600;
}

.crm-trend-up {
    color: #10B981;
    display: inline-flex;
    align-items: center;
    gap: 4px;
}

.crm-trend-down {
    color: #EF4444;
    display: inline-flex;
    align-items: center;
    gap: 4px;
}

.crm-trend-subtext {
    color: #94A3B8;
    font-weight: 500;
    font-size: 0.78rem;
}

/* -------------------------------------------------------------
   WHITE CARD CONTAINER (CHARTS & WIDGETS)
------------------------------------------------------------- */
.crm-card {
    background: #FFFFFF;
    border: 1px solid #E2E8F0;
    border-radius: 16px;
    padding: 22px 24px;
    box-shadow: 0 2px 10px rgba(15, 23, 42, 0.03);
    margin-bottom: 20px;
    position: relative;
}

.crm-card-header {
    display: flex;
    justify-content: space-between;
    align-items: center;
    margin-bottom: 14px;
}

.crm-card-title {
    font-size: 1.05rem;
    font-weight: 700;
    color: #0F172A;
    margin: 0;
}

.crm-card-subtitle {
    font-size: 0.78rem;
    color: #94A3B8;
    margin-top: 2px;
}

.crm-pill-filter {
    display: inline-flex;
    align-items: center;
    gap: 6px;
    padding: 5px 14px;
    background: #F8FAFC;
    border: 1px solid #E2E8F0;
    border-radius: 20px;
    font-size: 0.78rem;
    font-weight: 600;
    color: #475569;
    cursor: pointer;
}

/* -------------------------------------------------------------
   CARD CONTAINERS & CHART WRAPPERS
------------------------------------------------------------- */
div[data-testid="stVerticalBlockBorderWrapper"] {
    background: #FFFFFF !important;
    border: 1px solid #E2E8F0 !important;
    border-radius: 14px !important;
    box-shadow: 0 1px 3px rgba(15, 23, 42, 0.03), 0 4px 12px rgba(15, 23, 42, 0.02) !important;
    padding: 16px 20px 8px 20px !important;
    margin-bottom: 16px !important;
    transition: all 0.2s ease !important;
}

div[data-testid="stVerticalBlockBorderWrapper"]:hover {
    box-shadow: 0 4px 18px rgba(15, 23, 42, 0.05) !important;
    border-color: #CBD5E1 !important;
}

.crm-chart-header {
    display: flex;
    justify-content: space-between;
    align-items: center;
    margin-bottom: 8px;
    padding-bottom: 6px;
    border-bottom: 1px solid #F1F5F9;
}

/* -------------------------------------------------------------
   PROMPTIQ HORIZONTAL NAVIGATION TABS
------------------------------------------------------------- */
div[data-baseweb="tab-list"] {
    background: transparent !important;
    border: none !important;
    border-bottom: 2px solid #E2E8F0 !important;
    border-radius: 0 !important;
    padding: 0 !important;
    gap: 8px !important;
    margin-bottom: 22px !important;
    box-shadow: none !important;
}

div[data-baseweb="tab-highlight"] {
    display: none !important;
}

div[data-baseweb="tab-border"] {
    display: none !important;
}

button[data-baseweb="tab"] {
    background: transparent !important;
    border: none !important;
    border-bottom: 2.5px solid transparent !important;
    margin-bottom: -2px !important;
    color: #64748B !important;
    font-size: 0.88rem !important;
    font-weight: 600 !important;
    padding: 9px 18px !important;
    transition: all 0.15s ease !important;
    font-family: 'Inter', -apple-system, sans-serif !important;
}

button[data-baseweb="tab"]:hover {
    color: #0F172A !important;
    background: rgba(241, 245, 249, 0.7) !important;
    border-radius: 6px 6px 0 0 !important;
}

button[data-baseweb="tab"][aria-selected="true"] {
    background: transparent !important;
    border: none !important;
    border-bottom: 2.5px solid #2563EB !important;
    color: #2563EB !important;
    box-shadow: none !important;
    font-weight: 700 !important;
    border-radius: 0 !important;
}

button[data-baseweb="tab"][aria-selected="true"] * {
    color: #2563EB !important;
    font-weight: 700 !important;
}


/* -------------------------------------------------------------
   RIGHT SIDEBAR WIDGETS ("POPULAR PRODUCT" & "CHAT / AI FEED")
------------------------------------------------------------- */
.crm-widget-card {
    background: #FFFFFF;
    border: 1px solid #E2E8F0;
    border-radius: 16px;
    padding: 20px;
    box-shadow: 0 2px 10px rgba(15, 23, 42, 0.03);
    margin-bottom: 18px;
}

.crm-widget-title {
    font-size: 0.95rem;
    font-weight: 700;
    color: #0F172A;
    margin-bottom: 14px;
}

.crm-list-item {
    display: flex;
    align-items: center;
    gap: 12px;
    padding: 9px 0;
    border-bottom: 1px solid #F1F5F9;
}

.crm-list-item:last-child {
    border-bottom: none;
    padding-bottom: 0;
}

.crm-item-circle-icon {
    width: 38px;
    height: 38px;
    border-radius: 50%;
    background: #0F172A;
    color: #FFFFFF;
    display: flex;
    align-items: center;
    justify-content: center;
    font-size: 16px;
    flex-shrink: 0;
}

.crm-item-info {
    flex: 1;
    min-width: 0;
}

.crm-item-title {
    font-size: 0.86rem;
    font-weight: 700;
    color: #0F172A;
    white-space: nowrap;
    overflow: hidden;
    text-overflow: ellipsis;
}

.crm-item-subtext {
    font-size: 0.74rem;
    color: #94A3B8;
    white-space: nowrap;
    overflow: hidden;
    text-overflow: ellipsis;
}

.crm-item-badge {
    font-size: 0.78rem;
    font-weight: 700;
    color: #0284C7;
    font-family: 'JetBrains Mono', monospace;
}

/* -------------------------------------------------------------
   STATUS PILLS (GREEN, ORANGE, RED)
------------------------------------------------------------- */
.crm-status-pill {
    display: inline-block;
    padding: 4px 12px;
    border-radius: 20px;
    font-size: 0.76rem;
    font-weight: 700;
    text-align: center;
}

.crm-status-send {
    background: #DCFCE7;
    color: #15803D;
}

.crm-status-pending {
    background: #FFEDD5;
    color: #C2410C;
}

.crm-status-alert {
    background: #FEE2E2;
    color: #B91C1C;
}

/* -------------------------------------------------------------
   ANOMALY CARDS (RADAR)
------------------------------------------------------------- */
.rp-anomaly-card {
    background: #FFFFFF;
    border-radius: 12px;
    padding: 16px 18px;
    margin-bottom: 12px;
    border: 1px solid #E2E8F0;
    border-left: 4px solid #2563EB;
    box-shadow: 0 1px 4px rgba(15, 23, 42, 0.03);
    transition: all 0.2s ease;
}

.rp-anomaly-card:hover {
    transform: translateX(4px);
    box-shadow: 0 4px 16px rgba(15, 23, 42, 0.06);
    border-color: #CBD5E1;
}

.badge-drop {
    border-left-color: #EF4444;
    background: linear-gradient(90deg, #FEF2F2 0%, #FFFFFF 100%);
}

.badge-spike {
    border-left-color: #F59E0B;
    background: linear-gradient(90deg, #FFFBEB 0%, #FFFFFF 100%);
}

.badge-recovery {
    border-left-color: #10B981;
    background: linear-gradient(90deg, #ECFDF5 0%, #FFFFFF 100%);
}

.badge-underperform {
    border-left-color: #2563EB;
    background: linear-gradient(90deg, #EFF6FF 0%, #FFFFFF 100%);
}

.badge-margin {
    border-left-color: #0EA5E9;
    background: linear-gradient(90deg, #F0F9FF 0%, #FFFFFF 100%);
}

.rp-anom-header {
    display: flex;
    justify-content: space-between;
    align-items: center;
    margin-bottom: 6px;
}

.rp-anom-tag {
    font-size: 0.72rem;
    font-weight: 700;
    text-transform: uppercase;
    letter-spacing: 0.04em;
    padding: 2px 8px;
    border-radius: 4px;
}

.rp-anom-tag-drop { background: #FEE2E2; color: #991B1B; border: 1px solid #FCA5A5; }
.rp-anom-tag-spike { background: #FEF3C7; color: #92400E; border: 1px solid #FCD34D; }
.rp-anom-tag-recovery { background: #D1FAE5; color: #065F46; border: 1px solid #6EE7B7; }
.rp-anom-tag-underperform { background: #DBEAFE; color: #1E40AF; border: 1px solid #93C5FD; }
.rp-anom-tag-margin { background: #E0F2FE; color: #0369A1; border: 1px solid #BAE6FD; }

.rp-anom-title {
    font-size: 0.92rem;
    font-weight: 700;
    color: #0F172A;
}

.rp-anom-detail {
    font-size: 0.82rem;
    color: #475569;
    line-height: 1.45;
    margin-bottom: 8px;
}

.rp-anom-action {
    font-size: 0.76rem;
    color: #334155;
    background: #F8FAFC;
    padding: 6px 10px;
    border-radius: 6px;
    border-left: 2px solid #2563EB;
}

/* -------------------------------------------------------------
   EXECUTIVE MEMO CONTAINER
------------------------------------------------------------- */
.rp-memo-container {
    background: #FFFFFF;
    border: 1px solid #E2E8F0;
    border-radius: 16px;
    padding: 26px 30px;
    box-shadow: 0 2px 14px rgba(15, 23, 42, 0.04);
    color: #1E293B;
    line-height: 1.6;
}

.rp-memo-container h1, .rp-memo-container h2, .rp-memo-container h3 {
    color: #0F172A !important;
    font-weight: 700;
    margin-top: 18px;
    margin-bottom: 8px;
}

.rp-memo-container ul {
    color: #334155;
}

.rp-memo-badge {
    display: inline-block;
    padding: 4px 12px;
    border-radius: 20px;
    font-size: 0.72rem;
    font-weight: 700;
    text-transform: uppercase;
    letter-spacing: 0.06em;
    background: #EFF6FF;
    color: #2563EB;
    border: 1px solid #BFDBFE;
    margin-bottom: 12px;
}

/* -------------------------------------------------------------
   BUTTONS (PRIMARY ROYAL BLUE GRADIENT & CRISP WHITE DOWNLOAD)
------------------------------------------------------------- */
.stButton > button[kind="primary"], .stButton > button {
    background: linear-gradient(135deg, #2563EB 0%, #1D4ED8 100%) !important;
    color: #FFFFFF !important;
    border: none !important;
    border-radius: 10px !important;
    font-weight: 600 !important;
    padding: 9px 20px !important;
    transition: all 0.2s ease !important;
    box-shadow: 0 2px 10px rgba(37, 99, 235, 0.3) !important;
}

.stButton > button:hover {
    transform: translateY(-1px) !important;
    box-shadow: 0 4px 18px rgba(37, 99, 235, 0.45) !important;
}

.stDownloadButton > button {
    background: #FFFFFF !important;
    color: #0F172A !important;
    border: 1px solid #CBD5E1 !important;
    border-radius: 10px !important;
    font-weight: 600 !important;
    transition: all 0.2s ease !important;
    box-shadow: 0 1px 3px rgba(0, 0, 0, 0.04) !important;
}

.stDownloadButton > button:hover {
    background: #F8FAFC !important;
    border-color: #2563EB !important;
    color: #2563EB !important;
    box-shadow: 0 2px 8px rgba(37, 99, 235, 0.15) !important;
}

/* Sidebar Button Overrides (Dark Enterprise Theme) */
section[data-testid="stSidebar"] .stButton > button {
    background: #112236 !important;
    border: 1px solid #1E3A5F !important;
    color: #F8FAFC !important;
    font-size: 0.82rem !important;
    padding: 7px 14px !important;
    box-shadow: none !important;
    border-radius: 8px !important;
    font-weight: 600 !important;
    transition: all 0.15s ease !important;
}

section[data-testid="stSidebar"] .stButton > button:hover {
    border-color: #38BDF8 !important;
    background: #19314C !important;
    color: #FFFFFF !important;
}

section[data-testid="stSidebar"] .stButton > button[kind="primary"] {
    background: linear-gradient(135deg, #0EA5E9 0%, #0284C7 100%) !important;
    border: none !important;
    color: #FFFFFF !important;
    box-shadow: 0 2px 10px rgba(14, 165, 233, 0.35) !important;
}

section[data-testid="stSidebar"] .stButton > button[kind="primary"]:hover {
    background: linear-gradient(135deg, #38BDF8 0%, #0EA5E9 100%) !important;
    box-shadow: 0 4px 14px rgba(14, 165, 233, 0.5) !important;
}

/* Dataframe Overrides */
div[data-testid="stDataFrame"] {
    border: 1px solid #E2E8F0 !important;
    border-radius: 12px !important;
    overflow: hidden !important;
    background: #FFFFFF !important;
    box-shadow: 0 1px 4px rgba(0, 0, 0, 0.02) !important;
}

/* Glass Card Helper */
.rp-glass-card {
    background: #FFFFFF;
    border: 1px solid #E2E8F0;
    border-radius: 16px;
    padding: 22px;
    box-shadow: 0 2px 10px rgba(15, 23, 42, 0.03);
    margin-bottom: 20px;
}
</style>
"""
