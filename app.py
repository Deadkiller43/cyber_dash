import streamlit as st
import pandas as pd
import numpy as np
import time
from data.loader import load_dataset, preprocess_dataset
from modules.anomaly import detect_anomalies_zscore
from modules.bias import simulate_ai_decisions

# ------------------ Dashboard Layout ------------------ #
st.set_page_config(page_title="AI SaaS Dashboard", layout="wide")

# Top Banner
st.markdown(
    "<h1 style='text-align:center; color:white; background:#4A90E2; padding:15px; border-radius:10px;'>"
    "🚀 AI SaaS Dashboard — Anomaly Detection & Responsible AI"
    "</h1>",
    unsafe_allow_html=True
)

# Load Data
try:
    df_raw = load_dataset("kaggle_data.txt")
    df_clean, used_col = preprocess_dataset(df_raw)
    df_detected = detect_anomalies_zscore(df_clean, thresh=3)
except Exception as e:
    st.error(f"❌ Failed to load dataset: {e}")
    st.stop()

# ------------------ Layout: Left + Right Panels ------------------ #
col1, col2 = st.columns([1, 2])

# ------------------ LEFT PANEL: Logs & Alerts ------------------ #
with col1:
    st.subheader("📜 Log Stream / Alerts")
    log_placeholder = st.empty()

    # Show recent anomalies as alerts
    anomalies = df_detected[df_detected["anomaly"]]
    if anomalies.empty:
        st.success("✅ No anomalies detected in the stream.")
    else:
        for _, row in anomalies.head(5).iterrows():
            time_val = row.get("time", "N/A")
            st.warning(f"⚠️ Anomaly at time {time_val} — value = {row['value']:.2f}")
            time.sleep(0.3)  # simulate streaming alert

# ------------------ RIGHT PANEL: Charts ------------------ #
with col2:
    st.subheader(f"📈 Anomaly Detection on `{used_col}`")

    # Highlight anomalies
    chart_df = df_detected.copy()
    chart_df["anomaly_marker"] = np.where(chart_df["anomaly"], chart_df["value"], np.nan)

    st.line_chart(chart_df.set_index("time")[["value"]], height=400)

    # Overlay anomalies as red dots
    st.scatter_chart(
    chart_df.set_index("time")[["anomaly_marker"]],
    color="#FF0000",  # red in hex
    size=50
    )

# ------------------ Responsible AI / Bias Awareness ------------------ #
st.markdown("---")
st.subheader("🤖 Responsible AI — Bias Awareness Simulation")

with st.spinner("AI is thinking... 🧠"):
    time.sleep(2)
bias_df = simulate_ai_decisions()

# Color coding for bias awareness
def highlight_bias(row):
    color = "background-color: red; color: white;" if row["flagged"] else "background-color: green; color: white;"
    return [color] * len(row)

st.dataframe(bias_df.style.apply(highlight_bias, axis=1), height=250)

# ------------------ Governance Tips ------------------ #
st.markdown("---")
st.info("💡 Governance Tip: Always monitor both **system anomalies** and **AI fairness** in decision-making pipelines.")
