import streamlit as st
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go
from datetime import datetime
from pathlib import Path

from sidebar import show_sidebar
# 🔐 Protect dashboard
if not st.session_state.get("logged_in"):
    st.switch_page("app.py")

# ---------------- PAGE CONFIG ----------------
st.set_page_config(
    page_title="Dashboard | Crypto Risk Analyzer",
    layout="wide"
)
show_sidebar()
# ---------------- LOGIN CHECK ----------------
if "logged_in" not in st.session_state:
    st.error("❌ Please login first")
    st.stop()

# ---------------- CUSTOM CSS ----------------
st.markdown("""
<style>

.main {
    background-color: #050816;
}

/* Generic cards (FEATURE BOXES) */
.card {
    background: radial-gradient(circle at top left, #1f2937, #020617);
    padding: 20px;
    border-radius: 14px;
    text-align: center;
    color: #e5e7eb;
    border: 1px solid rgba(56,189,248,0.3);

    /* 🔥 SAME SIZE FIX */
    height: 160px;
    display: flex;
    flex-direction: column;
    justify-content: center;
}

.card h4 {
    color: #38bdf8;
    margin-bottom: 8px;
}

.card p {
    font-size: 14px;
    margin: 0;
}

/* KPI cards */
.kpi-card {
    background: linear-gradient(135deg, #0f172a, #022c42);
    padding: 18px 20px;
    border-radius: 14px;
    border: 1px solid rgba(56,189,248,0.35);
    color: #e5e7eb;
}

.kpi-label {
    font-size: 13px;
    color: #9ca3af;
}

.kpi-value {
    font-size: 26px;
    font-weight: 700;
    color: #38bdf8;
}

.kpi-subtext {
    font-size: 12px;
    color: #6b7280;
}
/* Left info panel styling */
.info-box {
    background: linear-gradient(145deg, #0b1220, #020617);
    padding: 22px;
    border-radius: 16px;
    border: 1px solid rgba(56,189,248,0.35);
    color: #c7d2fe;
}

/* Headings inside box */
.info-box h4 {
    color: #38bdf8;
    margin-bottom: 10px;
}

/* Bullet list */
.info-box ul {
    padding-left: 18px;
    font-size: 14px;
    line-height: 1.7;
}

.info-box li {
    margin-bottom: 6px;
}

/* Section icons */
.info-title {
    display: flex;
    align-items: center;
    gap: 8px;
}
</style>

""", unsafe_allow_html=True)   
   
# ---------------- HERO TITLE ----------------
st.markdown(
    "<h1 style='text-align:center;color:#38bdf8;'>Crypto Risk Analytics Dashboard</h1>",
    unsafe_allow_html=True
)

st.markdown(
    "<p style='text-align:center;color:#9ca3af;'>Price trends, volatility, and risk–return analytics for multiple cryptocurrencies</p>",
    unsafe_allow_html=True
)

st.markdown("<br>", unsafe_allow_html=True)

# ---------------- FEATURE CARDS ROW ----------------
c1, c2, c3, c4 = st.columns(4)

with c1:
    st.markdown("""
    <div class='card'>
        <h4>⚠️ Risk Monitoring</h4>
        <p>Track volatility and downside risk.</p>
    </div>
    """, unsafe_allow_html=True)

with c2:
    st.markdown("""
    <div class='card'>
        <h4>⏱️ Time-Series View</h4>
        <p>Price & volatility across dates.</p>
    </div>
    """, unsafe_allow_html=True)

with c3:
    st.markdown("""
    <div class='card'>
        <h4>📈 Risk–Return</h4>
        <p>Scatter plot of risk vs returns.</p>
    </div>
    """, unsafe_allow_html=True)

with c4:
    st.markdown("""
    <div class='card'>
        <h4>🎯 KPIs</h4>
        <p>Sharpe ratio and summary metrics.</p>
    </div>
    """, unsafe_allow_html=True)

st.markdown("<br>", unsafe_allow_html=True)

# ---------------- LOAD PROCESSED DATA ----------------
base_dir = Path(__file__).resolve().parents[1]

prices_path = base_dir / "cleaned_prices.csv"
returns_path = base_dir / "processed_returns.csv"
vol_path = base_dir / "rolling_volatility.csv"
metrics_path = base_dir / "risk_metrics_table.csv"

@st.cache_data
def load_data():
    prices = pd.read_csv(prices_path, parse_dates=["date"])
    returns = pd.read_csv(returns_path, parse_dates=["date"])
    vol = pd.read_csv(vol_path, parse_dates=["date"])

    # Risk metrics table (Daily Vol, Annual Vol %, Sharpe, Beta, VaR)
    metrics = pd.read_csv(metrics_path)
    metrics = metrics.rename(columns={metrics.columns[0]: "Crypto"})

    return prices, returns, vol, metrics

prices_df, returns_df, vol_df, metrics_df = load_data()

crypto_cols = [c for c in prices_df.columns if c != "date"]
min_date = prices_df["date"].min()
max_date = prices_df["date"].max()

top_mid = st.container()

with top_mid:
    st.markdown("#### Filters")
    selected_coins = st.multiselect(
        "Choose cryptocurrencies",
        options=crypto_cols,
        default=crypto_cols
    )
    date_range = st.date_input(
        "Date range",
        value=(min_date, max_date),
        min_value=min_date,
        max_value=max_date
    )
if not selected_coins:
    st.warning("Please select at least one cryptocurrency to view the dashboard.")
    st.stop()

start_date, end_date = map(pd.to_datetime, date_range)

mask = (prices_df["date"] >= start_date) & (prices_df["date"] <= end_date)
prices_sel = prices_df.loc[mask, ["date"] + selected_coins]
returns_sel = returns_df.loc[mask, ["date"] + selected_coins]
vol_sel = vol_df.loc[mask, ["date"] + selected_coins]

# ---------------- REQUIREMENTS PANEL + MAIN DASHBOARD ----------------
avg_daily_ret = returns_sel[selected_coins].mean() * 100
avg_vol = vol_sel[selected_coins].mean()

metrics_filtered = metrics_df[metrics_df["Crypto"].isin(selected_coins)]
avg_sharpe = metrics_filtered["Sharpe Ratio"].mean() if "Sharpe Ratio" in metrics_filtered.columns else float("nan")

st.markdown("<br>", unsafe_allow_html=True)

left_panel, main_panel = st.columns([1, 3])

with left_panel:
    st.markdown(
        """
        <div class="info-box" style="text-align:left;">
            <h4>📋 Requirements</h4>
            <ul style="font-size:13px; line-height:1.6;">
                <li>Interactive visualizations (Plotly/Matplotlib)</li>
                <li>Streamlit dashboard development</li>
                <li>Time-series graphs for price & volatility</li>
                <li>Risk-return plots and comparisons</li>
            </ul>
            <h4>📤Outputs</h4>
            <ul style="font-size:13px; line-height:1.6;">
                <li>Interactive dashboard with risk metrics</li>
                <li>Responsive UI with filters & selection</li>
            </ul>
        </div>
        """,
        unsafe_allow_html=True,
    )
with main_panel:
    st.markdown("### Crypto Risk Analytics Dashboard", unsafe_allow_html=True)

    # KPI cards
    k1, k2, k3, k4 = st.columns(4)

    with k1:
        st.markdown(
            f"""
            <div class="kpi-card">
                <div class="kpi-label">Avg Daily Return</div>
                <div class="kpi-value">{avg_daily_ret.mean():.2f}%</div>
                <div class="kpi-subtext">Across selected coins</div>
            </div>
            """,
            unsafe_allow_html=True,
        )

    with k2:
        st.markdown(
            f"""
            <div class="kpi-card">
                <div class="kpi-label">Avg Volatility</div>
                <div class="kpi-value">{avg_vol.mean():.2f}%</div>
                <div class="kpi-subtext">Rolling annualized (approx.)</div>
            </div>
            """,
            unsafe_allow_html=True,
        )

    with k3:
        sharpe_text = f"{avg_sharpe:.2f}" if pd.notna(avg_sharpe) else "N/A"
        st.markdown(
            f"""
            <div class="kpi-card">
                <div class="kpi-label">Avg Sharpe Ratio</div>
                <div class="kpi-value">{sharpe_text}</div>
                <div class="kpi-subtext">Risk-adjusted performance</div>
            </div>
            """,
            unsafe_allow_html=True,
        )

    with k4:
        risk_level = "Medium"
        if avg_vol.mean() > 70:
            risk_level = "High"
        elif avg_vol.mean() < 40:
            risk_level = "Low"
        st.markdown(
            f"""
            <div class="kpi-card">
                <div class="kpi-label">Overall Risk Level</div>
                <div class="kpi-value">{risk_level}</div>
                <div class="kpi-subtext">Based on volatility bands</div>
            </div>
            """,
            unsafe_allow_html=True,
        )

    # Price & volatility trends
    st.markdown("<br>", unsafe_allow_html=True)
    st.markdown("#### Price & Volatility Trends", unsafe_allow_html=True)

    col_price, col_vol = st.columns(2)

    with col_price:
        fig_price = go.Figure()
        for c in selected_coins:
            fig_price.add_trace(
                go.Scatter(
                    x=prices_sel["date"],
                    y=prices_sel[c],
                    mode="lines",
                    name=c,
                )
            )
        fig_price.update_layout(
            template="plotly_dark",
            height=360,
            title="Price vs Date",
            xaxis_title="Date",
            yaxis_title="Price (USD)",
            hovermode="x unified",
        )
        st.plotly_chart(fig_price, use_container_width=True)

    with col_vol:
        fig_vol = go.Figure()
        for c in selected_coins:
            fig_vol.add_trace(
                go.Scatter(
                    x=vol_sel["date"],
                    y=vol_sel[c],
                    mode="lines",
                    name=c,
                )
            )
        fig_vol.update_layout(
            template="plotly_dark",
            height=360,
            title="Volatility vs Date",
            xaxis_title="Date",
            yaxis_title="Volatility (%)",
            hovermode="x unified",
        )
        st.plotly_chart(fig_vol, use_container_width=True)

    # Risk–return scatter
    st.markdown("<br>", unsafe_allow_html=True)
    st.markdown("#### Risk–Return Analysis", unsafe_allow_html=True)

    annual_return = returns_df[selected_coins].mean() * 252 * 100

    scatter_df = pd.DataFrame(
        {
            "Crypto": selected_coins,
            "Volatility (%)": metrics_filtered.set_index("Crypto").reindex(selected_coins)["Annualized Volatility (%)"],
            "Average Return (%)": annual_return.values,
        }
    )

    fig_scatter = px.scatter(
        scatter_df,
        x="Volatility (%)",
        y="Average Return (%)",
        color="Crypto",
        size_max=18,
    )
    fig_scatter.update_layout(
        template="plotly_dark",
        height=380,
        xaxis_title="Volatility (Risk, %)",
        yaxis_title="Average Return (%)",
    )
    st.plotly_chart(fig_scatter, use_container_width=True)

    
    

