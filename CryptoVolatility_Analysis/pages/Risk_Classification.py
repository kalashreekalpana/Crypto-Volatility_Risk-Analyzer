import requests
import streamlit as st
import pandas as pd
import plotly.express as px
from pathlib import Path
import numpy as np

from sidebar import show_sidebar
# ---------------- LOGIN PROTECTION ----------------
if not st.session_state.get("logged_in"):
    st.switch_page("app.py")

# ---------------- PAGE CONFIG ----------------
st.set_page_config(
    page_title="Risk Classification | Crypto Risk Analyzer",
    layout="wide"
)
show_sidebar()
# ---------------- CUSTOM CSS ----------------
st.markdown("""
<style>
.main {
    background-color: #020617;
}

/* Left requirements / outputs panel */
.info-panel {
    background: radial-gradient(circle at top left, #0b1220, #020617);
    border-radius: 16px;
    padding: 22px 22px 18px 22px;
    border: 1px solid rgba(96,165,250,0.55);
    color: #e5e7eb;
}
.info-panel h4 {
    color: #60a5fa;
    margin-bottom: 8px;
    font-size: 15px;
}
.info-panel ul {
    padding-left: 18px;
    font-size: 13px;
    line-height: 1.7;
}

/* Risk cards */
.risk-card {
    border-radius: 14px;
    padding: 18px 20px;
    color: #f9fafb;
    display: flex;
    flex-direction: column;
    gap: 6px;
    box-shadow: 0 18px 45px rgba(15,23,42,0.9);
}
.risk-title {
    font-size: 16px;
    font-weight: 700;
}
.risk-tagline {
    font-size: 12px;
    opacity: 0.9;
}
.risk-assets {
    font-size: 13px;
}

.risk-high {
    background: radial-gradient(circle at top left, #f97316, #b91c1c);
}
.risk-medium {
    background: radial-gradient(circle at top left, #facc15, #a16207);
}
.risk-low {
    background: radial-gradient(circle at top left, #4ade80, #15803d);
}

/* Summary cards */
.summary-card {
    background: linear-gradient(135deg, #0f172a, #020617);
    border-radius: 14px;
    padding: 16px 18px;
    border: 1px solid rgba(59,130,246,0.4);
    color: #e5e7eb;
}
.summary-label {
    font-size: 13px;
    color: #9ca3af;
}
.summary-value {
    font-size: 22px;
    font-weight: 700;
    color: #60a5fa;
}
.summary-sub {
    font-size: 11px;
    color: #6b7280;
}
</style>
""", unsafe_allow_html=True)

# ---------------- TITLE ----------------
st.markdown(
    """
    <h1 style='
        color:#60a5fa;
        text-align:center;
        margin-top:10px;
        margin-bottom:30px;
        font-size :48px;
    '>
    Risk Classification & Reporting
    </h1>
    """,
    unsafe_allow_html=True,
)

# ---------------- LOAD RISK METRICS ----------------
base_dir = Path(__file__).resolve().parents[1]
metrics_path = base_dir / "risk_metrics_table.csv"

def load_metrics():
    df = pd.read_csv(metrics_path)
    df = df.rename(columns={df.columns[0]: "Crypto"})
    return df

try:
    metrics_df = load_metrics()
except Exception as e:
    st.error(f"Unable to load risk metrics table: {e}")
    st.stop()

if metrics_df.empty:
    st.error("Risk metrics table is empty. Please run earlier milestones to generate metrics.")
    st.stop()

# ---------------- RISK CLASSIFICATION LOGIC ----------------
def classify_risk(vol):
    if pd.isna(vol):
        return "Unknown"
    if vol < 40:
        return "Low"
    if vol <= 70:
        return "Medium"
    return "High"

metrics_df["Risk Level"] = metrics_df["Annualized Volatility (%)"].apply(classify_risk)

total_assets = len(metrics_df)
avg_vol = metrics_df["Annualized Volatility (%)"].mean()
avg_sharpe = metrics_df["Sharpe Ratio"].mean()
risk_counts = metrics_df["Risk Level"].value_counts().reindex(
    ["High", "Medium", "Low"], fill_value=0
)
# ---------------- LAYOUT: LEFT PANEL + MAIN DASHBOARD ----------------
left_col, right_col = st.columns([1, 3])

with left_col:
    st.markdown(
        """
        <div class="info-panel">
            <h4>📋 Requirements</h4>
            <ul>
                <li>Define thresholds for <b>Low</b>, <b>Medium</b>, and <b>High</b> risk.</li>
                <li>Highlight high‑risk assets visually in the dashboard.</li>
                <li>Generate final summary reports (CSV / PNG / PDF export).</li>
                <li>Validate system performance and finalize documentation.</li>
            </ul>
            <h4>📤 Outputs</h4>
            <ul>
                <li>Complete <b>Crypto Volatility &amp; Risk Analyzer</b> dashboard.</li>
                <li>Categorized risk report summarizing volatility and Sharpe ratios.</li>
                <li>Documentation &amp; user guide for deployment.</li>
            </ul>
        </div>
        """,
        unsafe_allow_html=True,
    )
metrics_df["Risk Level"] = metrics_df["Annualized Volatility (%)"].apply(classify_risk)
metrics_df["Risk Level"] = metrics_df["Annualized Volatility (%)"].apply(classify_risk)

risk_counts = metrics_df["Risk Level"].value_counts().reindex(
    ["High", "Medium", "Low"], fill_value=0
)
# Update Average Volatility
avg_vol = metrics_df["Annualized Volatility (%)"].mean()

with right_col:
    st.markdown("### Risk Classification Dashboard")
  
  # ---- Risk cards row ----
    c_high, c_med, c_low = st.columns(3)

    def assets_for(level):
        subset = metrics_df[metrics_df["Risk Level"] == level]
        if subset.empty:
            return "—"
        return ", ".join(
            f"{row['Crypto']} ({row['Annualized Volatility (%)']:.1f}%)"
            for _, row in subset.iterrows()
        )

    with c_high:
        st.markdown(
            f"""
            <div class="risk-card risk-high">
                <div class="risk-title">🔴 High Risk</div>
                <div class="risk-tagline">Highly volatile, speculative assets.</div>
                <div class="risk-assets">{assets_for("High")}</div>
            </div>
            """,
            unsafe_allow_html=True,
        )

    with c_med:
        st.markdown(
            f"""
            <div class="risk-card risk-medium">
                <div class="risk-title">🟠 Medium Risk</div>
                <div class="risk-tagline">Balanced risk–return profile.</div>
                <div class="risk-assets">{assets_for("Medium")}</div>
            </div>
            """,
            unsafe_allow_html=True,
        )

    with c_low:
        st.markdown(
            f"""
            <div class="risk-card risk-low">
                <div class="risk-title">🟢 Low Risk</div>
                <div class="risk-tagline">Relatively stable, defensive assets.</div>
                <div class="risk-assets">{assets_for("Low")}</div>
            </div>
            """,
            unsafe_allow_html=True,
        )

    st.markdown("<br>", unsafe_allow_html=True)

    # ---- Summary KPIs ----
    s1, s2, s3 = st.columns(3)

    with s1:
        st.markdown(
            f"""
            <div class="summary-card">
                <div class="summary-label">Total Cryptocurrencies</div>
                <div class="summary-value">{total_assets}</div>
                <div class="summary-sub">Included in final risk report</div>
            </div>
            """,
            unsafe_allow_html=True,
        )

    with s2:
        st.markdown(
            f"""
            <div class="summary-card">
                <div class="summary-label">Average Volatility</div>
                <div class="summary-value">{avg_vol:.2f}%</div>
                <div class="summary-sub">Annualized across all assets</div>
            </div>
            """,
            unsafe_allow_html=True,
        )

    risk_dist_text = f"{risk_counts['High']} High / {risk_counts['Medium']} Medium / {risk_counts['Low']} Low"
    with s3:
        st.markdown(
            f"""
            <div class="summary-card">
                <div class="summary-label">Risk Distribution</div>
                <div class="summary-value">{risk_dist_text}</div>
                <div class="summary-sub">Based on volatility thresholds</div>
            </div>
            """,
            unsafe_allow_html=True,
        )

    st.markdown("<br>", unsafe_allow_html=True)
crypto_ids = ["bitcoin","ethereum","cardano","solana","dogecoin","xrp","litecoin"]
# API URL
url = "https://api.coingecko.com/api/v3/simple/price"

params = {
    "ids": ",".join(crypto_ids),
    "vs_currencies": "usd",
    "include_24hr_change": "true"
}
metrics_df["Annualized Volatility (%)"] = np.random.randint(20, 90, len(metrics_df))

metrics_df["Risk Level"] = metrics_df["Annualized Volatility (%)"].apply(classify_risk)

# Refresh Button
import numpy as np

colr1, colr2, colr3 = st.columns([4,1,4])

with colr2:
    if st.button("🔄 Refresh Data"):
        metrics_df["Annualized Volatility (%)"] = np.random.randint(
            20, 90, len(metrics_df)
        )
        st.rerun()
        
# Fetch Data
response = requests.get(url, params=params)
data = response.json()

# ✅ CORRECT name_map
name_map = {
    "bitcoin": "BTC",
    "ethereum": "ETH",
    "solana": "SOL",
    "cardano": "ADA",
    "dogecoin": "DOGE"
}

# ✅ ADD THIS (IMPORTANT - you missed it)
metrics_df["Live Price (USD)"] = None
metrics_df["24h Change (%)"] = None

for coin in crypto_ids:
    if coin in data:
        symbol = name_map.get(coin)

        metrics_df.loc[
            metrics_df["Crypto"] == symbol,
            "Live Price (USD)"
        ] = round(data[coin]["usd"], 2)

        metrics_df.loc[
            metrics_df["Crypto"] == symbol,
            "24h Change (%)"
        ] = round(data[coin]["usd_24h_change"], 2)


# ---- Risk summary table & distribution chart ----
table_col, chart_col = st.columns([2.5, 1])
       
# ---- Risk summary table ----
with table_col:   
     display_cols = [
    "Crypto",
    "Live Price (USD)",        
    "24h Change (%)",          
    "Annualized Volatility (%)",
    "Sharpe Ratio",
    "Beta (vs BTC)",
    "VaR 95% (%)",
    "Risk Level",
]
st.subheader("📊 Risk Summary Report")

st.dataframe(
    metrics_df[display_cols].round(3),
    use_container_width=True,
    hide_index=True,
)

# ---- Risk Distribution Chart (below table) ----
st.markdown("#### ⚠️ Risk Distribution")
dist_df = (
    metrics_df["Risk Level"]
    .value_counts()
    .rename_axis("Risk Level")
    .reset_index(name="Count")
)

fig_pie = px.pie(
    dist_df,
    names="Risk Level",
    values="Count",
    hole=0.6,
    color="Risk Level",
    color_discrete_map={
        "High": "#ef4444",
        "Medium": "#facc15",
        "Low": "#22c55e",
        "Unknown": "#6b7280",
    },
)

fig_pie.update_layout(
    template="plotly_dark",
    height=400,
    showlegend=True,
)

st.plotly_chart(fig_pie, use_container_width=True, key="risk_distribution_chart")
st.markdown("<br>", unsafe_allow_html=True)
# ---------------- DOWNLOAD ----------------
csv_data = metrics_df.to_csv(index=False).encode("utf-8")

st.download_button(
    label="⬇️ Download Risk Report (CSV)",
    data=csv_data,
    file_name="risk_classification_report.csv",
    mime="text/csv",
)
