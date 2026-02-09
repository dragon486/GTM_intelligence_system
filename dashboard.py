import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt

# ---------------- PAGE CONFIG ----------------
st.set_page_config(
    page_title="Wavess 2.0 – GTM Intelligence Platform",
    page_icon="📊",
    layout="wide"
)

# ---------------- CUSTOM STYLES ----------------
st.markdown("""
<style>
.big-title {
    font-size: 42px;
    font-weight: 700;
}
.subtitle {
    font-size: 18px;
    color: gray;
}
.metric-card {
    background: #0f172a;
    padding: 18px;
    border-radius: 14px;
    color: white;
    text-align: center;
}
</style>
""", unsafe_allow_html=True)

# ---------------- HEADER ----------------
st.markdown('<div class="big-title">Wavess 2.0 – GTM Intelligence Platform</div>', unsafe_allow_html=True)
st.markdown('<div class="subtitle">Real-time market signals → AI-powered GTM insights → Strategic decisions</div>', unsafe_allow_html=True)

st.divider()

# ---------------- LOAD DATA ----------------
market_df = pd.read_csv("data/market_signals.csv")
market_summary_df = pd.read_csv("data/market_signal_summary.csv")
icp_df = pd.read_csv("data/icp_analysis.csv")
gtm_df = pd.read_csv("data/gtm_summary.csv")
gtm_insights_df = pd.read_csv("data/gtm_insights.csv")
transactions_df = pd.read_csv("data/transactions.csv")
peak_df = pd.read_csv("data/peak_failure_hours.csv")

# ---------------- EXECUTIVE METRICS ----------------
col1, col2, col3, col4 = st.columns(4)

with col1:
    st.metric("Market Signals", len(market_df))

with col2:
    st.metric("ICP Segments", len(icp_df))

with col3:
    st.metric("GTM Strategies", len(gtm_df))

with col4:
    st.metric("Active Insights", len(gtm_insights_df))

st.divider()

# ---------------- MARKET INTELLIGENCE ----------------
st.header("🌍 Market Intelligence")

col1, col2 = st.columns([2, 1])

with col1:
    st.subheader("Live Market Signals")
    st.dataframe(market_df, use_container_width=True, height=300)

with col2:
    st.subheader("Strategic Summary")
    st.dataframe(market_summary_df, use_container_width=True, height=300)

st.divider()

# ---------------- ICP INTELLIGENCE ----------------
st.header("🎯 Ideal Customer Profile (ICP) Intelligence")

st.dataframe(icp_df, use_container_width=True, height=250)

st.divider()

# ---------------- GTM STRATEGY ----------------
st.header("📈 Go-To-Market Strategy Engine")

col1, col2 = st.columns([1.5, 1])

with col1:
    st.subheader("Executive GTM Summary")
    st.dataframe(gtm_df, use_container_width=True, height=300)

with col2:
    st.subheader("Actionable AI Insights")
    for tip in gtm_insights_df.iloc[:, 0]:
        st.markdown(f"✅ **{tip}**")

st.divider()

# ---------------- OPERATIONAL INTELLIGENCE ----------------
st.header("Operational & Timing Intelligence")

col1, col2 = st.columns([1.5, 1])

with col1:
    st.subheader("Recent Transactions")
    st.dataframe(transactions_df.head(15), use_container_width=True, height=300)

with col2:
    st.subheader("Peak Failure Hours")
    st.dataframe(peak_df, use_container_width=True, height=300)

# ---------------- CHART ----------------
st.subheader("Failure Trend Analysis")

fig, ax = plt.subplots(figsize=(5, 2.5))
ax.plot(peak_df.iloc[:, 0], peak_df.iloc[:, 1], marker='o')
ax.set_xlabel("Hour")
ax.set_ylabel("Failures")
ax.set_title("Peak Failure Windows")

st.pyplot(fig, use_container_width=False)

st.divider()

# ---------------- FOOTER ----------------
st.success("GTM Intelligence Platform – Analysis Completed Successfully")
st.caption("Built for strategic founders, growth leaders & GTM teams")
