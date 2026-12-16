"""
Module: Bespoke Plotly Visualizations Engine (CRM.io Palette)
Generates ultra-clean, minimalist interactive BI charts featuring
the CRM.io executive color palette:
- #2563EB : Royal Electric Blue (Active highlights, primary accents)
- #0EA5E9 : Vivid Sky Blue (Spline charts, bar charts, workflow lines)
- #10B981 : Emerald Green (Positive growth, healthy margins)
- #FF5C38 : Warm Coral / Tangerine (Alerts, brand accents)
- #6366F1 : Electric Indigo (Multi-store categories)
- #0F172A : Deep Slate (Headings, primary typography)
- #64748B : Muted Slate (Axes labels, subtitles)
- #E2E8F0 : Subtle Grid & Border lines
"""

import plotly.graph_objects as go
import plotly.express as px
import pandas as pd
import numpy as np

# Exact CRM.io Palette
PALETTE = {
    "royal_blue": "#2563EB",
    "sky_blue": "#0EA5E9",
    "emerald": "#10B981",
    "coral": "#FF5C38",
    "indigo": "#6366F1",
    "card_white": "#FFFFFF",
    "text": "#0F172A",
    "text_muted": "#64748B",
    "grid": "rgba(226, 232, 240, 0.8)",
    "line_bg": "rgba(14, 165, 233, 0.08)"
}

STORE_COLORS = {
    "Bangalore MG Rd": "#2563EB",
    "Mumbai Central": "#0EA5E9",
    "Delhi CP": "#10B981",
    "Kolkata Park St": "#6366F1",
    "Pune FC Road": "#FF5C38"
}

def format_inr(value: float) -> str:
    """Format numbers into Indian Lakhs or Crores for chart labels."""
    if abs(value) >= 10000000:
        return f"₹{value/10000000:.2f} Cr"
    elif abs(value) >= 100000:
        return f"₹{value/100000:.2f} L"
    return f"₹{value:,.0f}"

def build_workflow_spline_chart(chain_kpis: pd.DataFrame) -> go.Figure:
    """
    Exact replica of the 'Recent Workflow' spline line chart from CRM.io:
    - Smooth bezier curve in vivid sky-blue (#0EA5E9)
    - Hollow circular markers at data points
    - Clean horizontal light grid lines, no vertical clutter
    """
    fig = go.Figure()
    weeks = [f"Wk {int(w)}" for w in chain_kpis["week"]]
    rev_lakhs = chain_kpis["revenue"] / 100000.0

    fig.add_trace(go.Scatter(
        x=weeks,
        y=rev_lakhs,
        mode="lines+markers",
        line=dict(color="#10B981", width=3, shape="spline"),
        marker=dict(
            size=7,
            color="#FFFFFF",
            line=dict(color="#10B981", width=2.5)
        ),
        hovertemplate="<b>%{x}</b><br>Revenue: <b>₹%{y:.1f} Lakhs</b><extra></extra>"
    ))

    fig.update_layout(
        paper_bgcolor="rgba(0,0,0,0)",
        plot_bgcolor="rgba(0,0,0,0)",
        margin=dict(l=10, r=10, t=10, b=10),
        font=dict(family="Inter, sans-serif"),
        xaxis=dict(
            showgrid=False,
            zeroline=False,
            showline=True,
            linecolor="#E2E8F0",
            color=PALETTE["text_muted"],
            tickfont=dict(size=10, family="Inter, sans-serif")
        ),
        yaxis=dict(
            showgrid=True,
            gridcolor=PALETTE["grid"],
            zeroline=False,
            color=PALETTE["text_muted"],
            tickfont=dict(size=10, family="Inter, sans-serif"),
            ticksuffix=" L"
        ),
        hoverlabel=dict(
            bgcolor="#FFFFFF",
            font_size=12,
            font_family="Inter, sans-serif",
            font_color="#0F172A",
            bordercolor="#CBD5E1"
        ),
        height=220
    )

    return fig

def build_marketing_bar_chart(chain_kpis: pd.DataFrame) -> go.Figure:
    """
    Vertical bar chart in PromptIQ / CRM executive style:
    - Clean vertical bars with rounded top corners
    - Clean minimal axes with Inter typography
    """
    fig = go.Figure()
    weeks = [f"Wk {int(w)}" for w in chain_kpis["week"]]
    rev_lakhs = chain_kpis["revenue"] / 100000.0

    # Clean gradient-like bar styling
    fig.add_trace(go.Bar(
        x=weeks,
        y=rev_lakhs,
        marker=dict(
            color="#0EA5E9",
            cornerradius=5
        ),
        hovertemplate="<b>%{x}</b><br>Volume: <b>₹%{y:.1f} Lakhs</b><extra></extra>"
    ))

    fig.update_layout(
        paper_bgcolor="rgba(0,0,0,0)",
        plot_bgcolor="rgba(0,0,0,0)",
        margin=dict(l=10, r=10, t=10, b=10),
        font=dict(family="Inter, sans-serif"),
        xaxis=dict(
            showgrid=False,
            zeroline=False,
            showline=True,
            linecolor="#E2E8F0",
            color=PALETTE["text_muted"],
            tickfont=dict(size=10, family="Inter, sans-serif")
        ),
        yaxis=dict(
            showgrid=True,
            gridcolor=PALETTE["grid"],
            zeroline=False,
            color=PALETTE["text_muted"],
            tickfont=dict(size=10, family="Inter, sans-serif"),
            ticksuffix=" L"
        ),
        hoverlabel=dict(
            bgcolor="#FFFFFF",
            font_size=12,
            font_family="Inter, sans-serif",
            font_color="#0F172A",
            bordercolor="#CBD5E1"
        ),
        height=220
    )

    return fig

def build_chain_trajectory_chart(chain_kpis: pd.DataFrame, anomalies: list = None) -> go.Figure:
    """
    Dual-axis modern chart (CRM.io Theme):
    - Primary Y: Weekly Gross Revenue (Bars with vivid sky blue fill)
    - Secondary Y: Consolidated Margin % (Emerald spline line with markers)
    - Anomaly pins at flagged weeks
    """
    fig = go.Figure()

    weeks = [f"Week {int(w)}" for w in chain_kpis["week"]]
    revs = chain_kpis["revenue"]
    margins = chain_kpis["margin_pct"]

    # 1. Bar Chart: Revenue
    fig.add_trace(go.Bar(
        x=weeks,
        y=revs,
        name="Total Revenue",
        marker=dict(
            color="#0EA5E9",
            cornerradius=6
        ),
        hovertemplate="<b>%{x}</b><br>Revenue: <b>₹%{y:,.0f}</b><extra></extra>",
        yaxis="y"
    ))

    # 2. Line Chart: Margin %
    fig.add_trace(go.Scatter(
        x=weeks,
        y=margins,
        name="Profit Margin %",
        mode="lines+markers",
        line=dict(color="#10B981", width=3, shape="spline"),
        marker=dict(size=8, color="#FFFFFF", line=dict(color="#10B981", width=2.5)),
        hovertemplate="<b>%{x}</b><br>Profit Margin: <b>%{y:.1f}%</b><extra></extra>",
        yaxis="y2"
    ))

    # 3. Add Anomaly Annotations if present
    if anomalies:
        for a in anomalies:
            w_idx = int(a["week"])
            if 1 <= w_idx <= len(weeks):
                w_str = weeks[w_idx - 1]
                if "DROP" in a.get("type", ""):
                    fig.add_annotation(
                        x=w_str,
                        y=revs.iloc[w_idx - 1],
                        text="⚠️ Drop Detected",
                        showarrow=True,
                        arrowhead=2,
                        arrowsize=1,
                        arrowwidth=1.5,
                        arrowcolor="#EF4444",
                        ax=0,
                        ay=-35,
                        bgcolor="rgba(254, 242, 242, 0.95)",
                        bordercolor="#EF4444",
                        borderwidth=1,
                        borderpad=5,
                        font=dict(size=10, color="#B91C1C", family="Inter, sans-serif")
                    )
                elif "SPIKE" in a.get("type", "") and "Mumbai" in a.get("store", ""):
                    fig.add_annotation(
                        x=w_str,
                        y=revs.iloc[w_idx - 1],
                        text="🚀 Promo Surge",
                        showarrow=True,
                        arrowhead=2,
                        arrowsize=1,
                        arrowwidth=1.5,
                        arrowcolor="#F59E0B",
                        ax=0,
                        ay=-35,
                        bgcolor="rgba(254, 243, 199, 0.95)",
                        bordercolor="#F59E0B",
                        borderwidth=1,
                        borderpad=5,
                        font=dict(size=10, color="#92400E", family="Inter, sans-serif")
                    )

    fig.update_layout(
        title=dict(
            text="Weekly Sales & Profit Margin Trend",
            font=dict(family="Inter, sans-serif", size=15, color=PALETTE["text"])
        ),
        paper_bgcolor="rgba(0,0,0,0)",
        plot_bgcolor="rgba(0,0,0,0)",
        margin=dict(l=20, r=20, t=50, b=20),
        legend=dict(
            orientation="h",
            yanchor="bottom",
            y=1.02,
            xanchor="right",
            x=1,
            font=dict(color=PALETTE["text_muted"], size=11)
        ),
        xaxis=dict(
            showgrid=False,
            zeroline=False,
            color=PALETTE["text_muted"],
            tickfont=dict(size=11, family="Inter, sans-serif")
        ),
        yaxis=dict(
            title=dict(text="Revenue (INR)", font=dict(color=PALETTE["text_muted"], size=11)),
            showgrid=True,
            gridcolor=PALETTE["grid"],
            zeroline=False,
            color=PALETTE["text_muted"],
            tickfont=dict(size=10)
        ),
        yaxis2=dict(
            title=dict(text="Margin %", font=dict(color="#10B981", size=11)),
            showgrid=False,
            zeroline=False,
            overlaying="y",
            side="right",
            color="#10B981",
            tickfont=dict(size=10),
            ticksuffix="%"
        ),
        hovermode="x unified",
        hoverlabel=dict(
            bgcolor="#FFFFFF",
            font_size=12,
            font_family="Inter, sans-serif",
            font_color="#0F172A",
            bordercolor="#E2E8F0"
        ),
        height=340
    )

    return fig

def build_store_comparison_chart(store_kpis: pd.DataFrame) -> go.Figure:
    """Multi-line trend chart comparing weekly revenue across all stores (CRM.io Theme)."""
    fig = go.Figure()
    color_cycle = ["#2563EB", "#10B981", "#F59E0B", "#EF4444", "#8B5CF6", "#06B6D4", "#EC4899"]

    stores = sorted(store_kpis["store"].unique())
    for idx, store in enumerate(stores):
        s_data = store_kpis[store_kpis["store"] == store].sort_values("week")
        color = STORE_COLORS.get(store, color_cycle[idx % len(color_cycle)])
        
        fig.add_trace(go.Scatter(
            x=[f"Wk {int(w)}" for w in s_data["week"]],
            y=s_data["revenue"],
            name=store,
            mode="lines+markers",
            line=dict(color=color, width=2.5, shape="spline"),
            marker=dict(size=6, color="#FFFFFF", line=dict(color=color, width=2)),
            hovertemplate=f"<b>{store}</b><br>Revenue: <b>₹%{{y:,.0f}}</b><br>Margin: %{{customdata:.1f}}%<extra></extra>",
            customdata=s_data["margin_pct"]
        ))

    fig.update_layout(
        title=dict(
            text="Weekly Sales Comparison Across Stores",
            font=dict(family="Inter, sans-serif", size=15, color=PALETTE["text"])
        ),
        paper_bgcolor="rgba(0,0,0,0)",
        plot_bgcolor="rgba(0,0,0,0)",
        margin=dict(l=20, r=20, t=45, b=70),
        legend=dict(
            orientation="h",
            yanchor="top",
            y=-0.18,
            xanchor="center",
            x=0.5,
            font=dict(color=PALETTE["text"], size=11)
        ),
        xaxis=dict(
            showgrid=False,
            color=PALETTE["text_muted"],
            tickfont=dict(size=11)
        ),
        yaxis=dict(
            title=dict(text="Weekly Sales (INR)", font=dict(color=PALETTE["text_muted"], size=11)),
            showgrid=True,
            gridcolor=PALETTE["grid"],
            color=PALETTE["text_muted"],
            tickfont=dict(size=10)
        ),
        hovermode="x unified",
        hoverlabel=dict(bgcolor="#FFFFFF", font_size=12, font_color="#0F172A", bordercolor="#CBD5E1"),
        height=360
    )

    return fig

def build_category_donut_chart(df: pd.DataFrame, store_filter: str = None) -> go.Figure:
    """Donut chart for category sales mix (CRM.io Theme)."""
    data = df.copy()
    if store_filter and store_filter != "All Stores":
        data = data[data["store"] == store_filter]

    cat_summary = data.groupby("category")["revenue"].sum().reset_index()

    # Exact palette-aligned category colors
    colors = ["#2563EB", "#0EA5E9", "#10B981", "#FF5C38"]

    fig = go.Figure(data=[go.Pie(
        labels=cat_summary["category"],
        values=cat_summary["revenue"],
        hole=0.6,
        marker=dict(colors=colors, line=dict(color="#FFFFFF", width=2.5)),
        textinfo="percent+label",
        textfont=dict(family="Inter, sans-serif", size=11, color="#FFFFFF"),
        hovertemplate="<b>%{label}</b><br>Revenue: ₹%{value:,.0f}<br>Share: %{percent}<extra></extra>"
    )])

    title_text = f"Sales by Category: {store_filter}" if store_filter else "Sales by Category (All Stores)"
    fig.update_layout(
        title=dict(
            text=title_text,
            font=dict(family="Inter, sans-serif", size=14, color=PALETTE["text"])
        ),
        paper_bgcolor="rgba(0,0,0,0)",
        plot_bgcolor="rgba(0,0,0,0)",
        margin=dict(l=10, r=10, t=40, b=10),
        showlegend=False,
        hoverlabel=dict(bgcolor="#FFFFFF", font_color="#0F172A", bordercolor="#CBD5E1"),
        height=280
    )

    return fig

def build_statistical_outlier_scatter(store_kpis: pd.DataFrame) -> go.Figure:
    """Scatter plot: Weekly Revenue vs Profit Margin % surfacing outliers (CRM.io Theme)."""
    fig = go.Figure()

    for store in store_kpis["store"].unique():
        s_data = store_kpis[store_kpis["store"] == store]
        color = STORE_COLORS.get(store, "#2563EB")
        
        fig.add_trace(go.Scatter(
            x=s_data["revenue"],
            y=s_data["margin_pct"],
            mode="markers+text",
            name=store,
            text=[f"W{int(w)}" for w in s_data["week"]],
            textposition="top center",
            textfont=dict(size=9, color=PALETTE["text_muted"], family="Inter, sans-serif"),
            marker=dict(
                size=12,
                color=color,
                line=dict(color="#FFFFFF", width=2),
                opacity=0.9
            ),
            hovertemplate=f"<b>{store}</b> (Week %{{text}})<br>Revenue: ₹%{{x:,.0f}}<br>Margin: %{{y:.1f}}%<extra></extra>"
        ))

    # Add benchmark reference lines
    avg_rev = store_kpis["revenue"].mean()
    avg_margin = store_kpis["margin_pct"].mean()

    fig.add_hline(
        y=avg_margin, 
        line_dash="dot", 
        line_color="rgba(15, 23, 42, 0.4)",
        annotation_text="Average Margin (38.8%)",
        annotation_position="bottom right",
        annotation_font=dict(size=10, color="#0F172A", family="Inter, sans-serif")
    )
    
    fig.add_vline(
        x=avg_rev * 0.5, 
        line_dash="dot", 
        line_color="rgba(239, 68, 68, 0.6)",
        annotation_text="Low Sales Alert Line",
        annotation_position="top left",
        annotation_font=dict(size=10, color="#EF4444", family="Inter, sans-serif")
    )

    fig.update_layout(
        title=dict(
            text="Store Performance: Sales vs. Profit Margin",
            font=dict(family="Inter, sans-serif", size=15, color=PALETTE["text"])
        ),
        paper_bgcolor="rgba(0,0,0,0)",
        plot_bgcolor="rgba(0,0,0,0)",
        margin=dict(l=20, r=20, t=50, b=20),
        xaxis=dict(
            title=dict(text="Weekly Sales (INR)", font=dict(color=PALETTE["text_muted"], size=11)),
            showgrid=True,
            gridcolor=PALETTE["grid"],
            color=PALETTE["text_muted"],
            tickfont=dict(size=10)
        ),
        yaxis=dict(
            title=dict(text="Profit Margin %", font=dict(color=PALETTE["text_muted"], size=11)),
            showgrid=True,
            gridcolor=PALETTE["grid"],
            color=PALETTE["text_muted"],
            tickfont=dict(size=10),
            ticksuffix="%"
        ),
        legend=dict(
            orientation="h",
            yanchor="bottom",
            y=1.02,
            xanchor="right",
            x=1,
            font=dict(color=PALETTE["text_muted"], size=10)
        ),
        hoverlabel=dict(bgcolor="#FFFFFF", font_color="#0F172A", bordercolor="#CBD5E1"),
        height=340
    )

    return fig



def build_store_ranking_bar_chart(store_kpis: pd.DataFrame) -> go.Figure:
    """Simple, easy-to-read horizontal bar chart ranking stores by total revenue."""
    if store_kpis.empty:
        return go.Figure()

    summary = (
        store_kpis.groupby("store", as_index=False)
        .agg(revenue=("revenue", "sum"), profit=("profit", "sum"), margin_pct=("margin_pct", "mean"))
        .sort_values("revenue", ascending=True)
    )
    colors = ["#94A3B8" if m < 35 else "#2563EB" for m in summary["margin_pct"]]
    labels = [f"₹{v/100000:.1f}L ({m:.1f}% mgn)" for v, m in zip(summary["revenue"], summary["margin_pct"])]

    fig = go.Figure(
        go.Bar(
            x=summary["revenue"],
            y=summary["store"],
            orientation="h",
            marker=dict(color=colors, line=dict(width=0)),
            text=labels,
            textposition="auto",
            textfont=dict(family="Inter, sans-serif", size=11, color="#FFFFFF"),
            hovertemplate="<b>%{y}</b><br>Total Revenue: ₹%{x:,.0f}<br>Avg Margin: %{customdata:.1f}%<extra></extra>",
            customdata=summary["margin_pct"],
        )
    )
    fig.update_layout(
        title=dict(
            text="Total Sales by Store (Ranked)",
            font=dict(family="Inter, sans-serif", size=15, color=PALETTE["text"]),
        ),
        paper_bgcolor="rgba(0,0,0,0)",
        plot_bgcolor="rgba(0,0,0,0)",
        margin=dict(l=10, r=20, t=50, b=20),
        xaxis=dict(
            title=dict(text="Total Revenue (INR)", font=dict(color=PALETTE["text_muted"], size=11)),
            showgrid=True,
            gridcolor=PALETTE["grid"],
            color=PALETTE["text_muted"],
        ),
        yaxis=dict(showgrid=False, color=PALETTE["text"], tickfont=dict(size=11)),
        hoverlabel=dict(bgcolor="#FFFFFF", font_color="#0F172A", bordercolor="#CBD5E1"),
        height=340,
    )
    return fig


def build_single_store_weekly_chart(store_slice: pd.DataFrame, store_name: str) -> go.Figure:
    """Clean weekly revenue & profit bar chart for a single selected store."""
    if store_slice.empty:
        return go.Figure()

    df = store_slice.sort_values("week")
    weeks = [f"Week {int(w)}" for w in df["week"]]

    fig = go.Figure()
    fig.add_trace(
        go.Bar(
            x=weeks,
            y=df["revenue"],
            name="Revenue",
            marker_color="#2563EB",
            hovertemplate="<b>%{x}</b><br>Revenue: ₹%{y:,.0f}<extra></extra>",
        )
    )
    fig.add_trace(
        go.Bar(
            x=weeks,
            y=df["profit"],
            name="Profit",
            marker_color="#10B981",
            hovertemplate="<b>%{x}</b><br>Profit: ₹%{y:,.0f}<extra></extra>",
        )
    )
    fig.update_layout(
        title=dict(
            text=f"Weekly Revenue & Profit — {store_name}",
            font=dict(family="Inter, sans-serif", size=14, color=PALETTE["text"]),
        ),
        barmode="group",
        paper_bgcolor="rgba(0,0,0,0)",
        plot_bgcolor="rgba(0,0,0,0)",
        margin=dict(l=10, r=10, t=45, b=20),
        legend=dict(orientation="h", yanchor="bottom", y=1.02, xanchor="right", x=1, font=dict(size=10)),
        xaxis=dict(showgrid=False, color=PALETTE["text_muted"]),
        yaxis=dict(showgrid=True, gridcolor=PALETTE["grid"], color=PALETTE["text_muted"]),
        hoverlabel=dict(bgcolor="#FFFFFF", font_color="#0F172A", bordercolor="#CBD5E1"),
        height=280,
    )
    return fig
