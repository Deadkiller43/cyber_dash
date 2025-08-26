import streamlit as st
from modules import anomaly, bias

def render_dashboard(ts_df, bias_df):
    st.markdown("## 🛡 AI Governance Dashboard")
    col1, col2 = st.columns([1, 2])

    with col1:
        bias.display_bias_table(bias_df)

    with col2:
        st.subheader("📊 Anomaly Detection")
        fig = anomaly.plot_anomalies(ts_df)
        st.plotly_chart(fig, use_container_width=True)
