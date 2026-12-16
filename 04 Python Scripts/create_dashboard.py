
import sqlite3
import pandas as pd
import plotly.graph_objects as go
from pathlib import Path
from html import escape

# Project locations
BASE_DIR = Path(__file__).resolve().parent.parent

db_path = BASE_DIR / "02 Processed Data" / "energy_monitoring.db"
anomaly_path = BASE_DIR / "02 Processed Data" / "anomaly_report.csv"
report_path = BASE_DIR / "08 Documentation" / "agent_report.txt"
output_path = BASE_DIR / "07 Visualizations" / "energy_dashboard.html"

print("CREATING ENERGY DASHBOARD...")

# Load energy data
conn = sqlite3.connect(db_path.as_uri() + "?mode=ro", uri=True)

try:
    df = pd.read_sql_query(
        "SELECT * FROM energy_demand", conn
    )
finally:
    conn.close()

df["timestamp"] = pd.to_datetime(df["timestamp"])
df = df.sort_values("timestamp")

monitor = pd.read_csv(anomaly_path)
monitor["timestamp"] = pd.to_datetime(monitor["timestamp"])
monitor = monitor.sort_values("timestamp")

# Calculate performance indicators
total = len(df)
average = df["demand_mwh"].mean()
peak = df["demand_mwh"].max()
anomalies = (monitor["status"] == "ANOMALY").sum()
insufficient = (
    monitor["status"] == "INSUFFICIENT BASELINE"
).sum()

# Project color palette
MIDNIGHT = "#0D1420"
OCEAN = "#192D40"
BLUE = "#247BA0"
MINT = "#35D0BA"
LAVENDER = "#B693F5"

# Chart styling
def style_chart(fig, title, y_label):
    fig.update_layout(
        title=title,
        template="plotly_dark",
        paper_bgcolor=OCEAN,
        plot_bgcolor=OCEAN,
        font=dict(color="#FFFFFF"),
        height=380,
        xaxis_title="",
        yaxis_title=y_label,
        hovermode="x unified",
        margin=dict(l=60, r=30, t=65, b=50)
    )
    return fig

# Chart 1: Electricity demand trends
fig1 = go.Figure()

fig1.add_trace(go.Scatter(
    x=df["timestamp"],
    y=df["demand_mwh"],
    mode="lines",
    name="Electricity Demand",
    line=dict(color=MINT, width=3),
    fill="tozeroy",
    fillcolor="rgba(53,208,186,0.08)"
))

style_chart(
    fig1,
    "Electricity Demand Trends",
    "Demand (MWh)"
)

# Chart 2: Average hourly demand
hourly = df.groupby(
    df["timestamp"].dt.hour
)["demand_mwh"].mean()

fig2 = go.Figure(go.Bar(
    x=hourly.index,
    y=hourly.values,
    marker_color=LAVENDER,
    name="Average Demand"
))

style_chart(
    fig2,
    "Average Demand by Reporting Hour",
    "Demand (MWh)"
)

# Chart 3: Statistical anomaly monitoring
fig3 = go.Figure()

fig3.add_trace(go.Scatter(
    x=monitor["timestamp"],
    y=monitor["z_score"],
    mode="lines+markers",
    name="Z-score",
    line=dict(color=MINT),
    connectgaps=False
))

flagged = monitor[monitor["status"] == "ANOMALY"]

fig3.add_trace(go.Scatter(
    x=flagged["timestamp"],
    y=flagged["z_score"],
    mode="markers",
    name="Anomaly",
    marker=dict(color="#FF647C", size=12)
))

fig3.add_hline(
    y=2.5,
    line_dash="dash",
    line_color="#FF647C"
)

fig3.add_hline(
    y=-2.5,
    line_dash="dash",
    line_color="#FF647C"
)

style_chart(
    fig3,
    "Anomaly Detection Monitoring",
    "Z-score"
)

# Read agent report safely
agent_report = escape(
    report_path.read_text(encoding="utf-8")
)

# Build dashboard
html = f"""
<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>Intelligent Energy Monitoring</title>

<style>
body {{
    background: {MIDNIGHT};
    color: white;
    font-family: Arial, sans-serif;
    padding: 30px;
    max-width: 1500px;
    margin: auto;
}}

h1 {{ color: {MINT}; }}
h2 {{ color: {LAVENDER}; }}
p {{ color: #A9B7C9; }}

.kpis {{
    display: grid;
    grid-template-columns:
        repeat(auto-fit, minmax(220px, 1fr));
    gap: 18px;
    margin: 30px 0;
}}

.card {{
    background: {OCEAN};
    padding: 24px;
    border-radius: 15px;
    border: 1px solid {BLUE};
}}

.value {{
    font-size: 30px;
    font-weight: bold;
    color: {MINT};
    margin-top: 12px;
}}

.chart {{
    margin: 20px 0;
    border-radius: 15px;
    overflow: hidden;
}}

pre {{
    white-space: pre-wrap;
    line-height: 1.7;
    color: {LAVENDER};
}}

footer {{
    text-align: center;
    color: #A9B7C9;
    padding: 30px;
}}
</style>
</head>

<body>

<h1>⚡ Intelligent Energy Monitoring</h1>
<p>ERCOT | Energy Intelligence & AI Governance</p>
<p>Data Engineering Portfolio — Tyra McGill</p>

<div class="kpis">

    <div class="card">
        Database Records
        <div class="value">{total:,}</div>
    </div>

    <div class="card">
        Average Hourly Demand
        <div class="value">{average:,.0f} MWh</div>
    </div>

    <div class="card">
        Peak Hourly Demand
        <div class="value">{peak:,.0f} MWh</div>
    </div>

    <div class="card">
        Detected Anomalies
        <div class="value">{anomalies}</div>
    </div>

    <div class="card">
        Observations Reviewed
        <div class="value">{len(monitor)}</div>
    </div>

    <div class="card">
        Insufficient Baseline
        <div class="value">{insufficient}</div>
    </div>

</div>

<p>Reporting period:
{df["timestamp"].min()} — {df["timestamp"].max()}</p>

<p>Timestamps use the original API reporting time.</p>

<div class="chart">
{fig1.to_html(full_html=False, include_plotlyjs=True)}
</div>

<div class="chart">
{fig2.to_html(full_html=False, include_plotlyjs=False)}
</div>

<div class="chart">
{fig3.to_html(full_html=False, include_plotlyjs=False)}
</div>

<div class="card">
    <h2>Monitoring Agent & Governance</h2>
    <pre>{agent_report}</pre>
</div>

<footer>
Source: U.S. Energy Information Administration (EIA)
<br>
Python | SQL | SQLite | ETL | Plotly
<br>
Educational prototype — Human oversight required.
<br>
Dashboard reflects the most recently processed data.
</footer>

</body>
</html>
"""


# Load generative AI insights
ai_path = BASE_DIR / "08 Documentation" / "ai_insights.txt"

if (
    ai_path.exists()
    and ai_path.stat().st_mtime >= report_path.stat().st_mtime
):
    ai_report = ai_path.read_text(encoding="utf-8")

    if ai_report.strip().startswith("AI GOVERNANCE FALLBACK"):
        ai_status = "FALLBACK MODE"
        status_color = "#F2AD88"
    else:
        ai_status = "HUMAN REVIEW REQUIRED"
        status_color = LAVENDER

else:
    ai_status = "AI INSIGHTS UNAVAILABLE"
    status_color = "#F2AD88"
    ai_report = "Refer to the current monitoring agent report."

# Create AI dashboard section
ai_section = f"""
<div class="card" style="margin-top: 25px;">
    <h2>Generative AI & Governance</h2>
    <p>Local LLM Integration | Qwen2.5 1.5B</p>

    <h3 style="color: {status_color};">
        {ai_status}
    </h3>

    <pre>{escape(ai_report)}</pre>

    <p>
        AI-generated explanations are not independently
        verified facts. Human oversight is required.
    </p>
</div>
"""

# Insert AI section before the footer
html = html.replace(
    "<footer>",
    ai_section + "\n<footer>",
    1
)

# Save dashboard
output_path.write_text(html, encoding="utf-8")

print("DASHBOARD CREATED SUCCESSFULLY!")
print(f"Dashboard saved to: {output_path}")

