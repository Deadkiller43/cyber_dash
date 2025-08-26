import time
import streamlit as st

def flash_alert(message: str, flashes=3, delay=0.5):
    placeholder = st.empty()
    for _ in range(flashes):
        placeholder.markdown(f"<div style='color:red; font-weight:700;'>{message}</div>", unsafe_allow_html=True)
        time.sleep(delay)
        placeholder.empty()
        time.sleep(0.2)

def ai_thinking(duration=1.5):
    with st.spinner("🤖 Analyzing decisions..."):
        time.sleep(duration)
