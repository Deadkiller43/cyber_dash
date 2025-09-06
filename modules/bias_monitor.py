import pandas as pd
import numpy as np
import streamlit as st
from datetime import datetime, timedelta
import time  # Add this import at the top

def generate_ai_decisions(n_decisions=10):
    """Generate simulated AI decisions with bias flags"""
    current_time = datetime.now()
    decisions = []
    
    action_types = [
        "Access Request", "Resource Allocation", 
        "Security Clearance", "Data Access"
    ]
    
    for i in range(n_decisions):
        timestamp = current_time - timedelta(minutes=i*2)
        action = np.random.choice(action_types)
        confidence = np.random.uniform(0.7, 0.99)
        is_biased = confidence < 0.85
        
        decisions.append({
            'timestamp': timestamp,
            'action_type': action,
            'decision': "Approved" if confidence > 0.8 else "Denied",
            'confidence': confidence,
            'bias_flag': is_biased,
            'review_status': "Pending Review" if is_biased else "Cleared"
        })
    
    return pd.DataFrame(decisions)

def display_bias_monitor():
    """Display AI bias monitoring dashboard"""
    decisions = generate_ai_decisions()
    
    # AI thinking animation
    with st.spinner("AI Ethics Module Analyzing..."):
        time.sleep(1)
    
    # Bias metrics
    bias_count = decisions['bias_flag'].sum()
    total_decisions = len(decisions)
    
    col1, col2 = st.columns(2)
    with col1:
        st.metric(
            "Bias Detection Rate",
            f"{(bias_count/total_decisions)*100:.1f}%",
            f"{bias_count} flagged decisions"
        )
    with col2:
        st.metric(
            "Average Confidence",
            f"{decisions['confidence'].mean():.2f}",
            "Above threshold"
        )
    
    # Style the dataframe
    def style_row(row):
        color = '#ff4b4b' if row.bias_flag else '#FFA500'
        return [f'background-color: {color}; color: white' for _ in row]
    
    styled_df = decisions.style\
        .apply(style_row, axis=1)\
        .set_table_styles([
            {'selector': 'thead',
             'props': [('background-color', '#E6E6E6'),
                      ('color', 'black'),
                      ('font-weight', 'bold'),
                      ('border-bottom', '2px solid black')]},
            {'selector': 'tr',
             'props': [('border-bottom', '1px solid black')]},
            {'selector': 'td',
             'props': [('padding', '8px')]}
        ])

    # Display recent decisions
    st.markdown("### Recent AI Decisions")
    st.dataframe(
        styled_df,
        column_config={
            "timestamp": "Time",
            "action_type": "Action",
            "decision": "Decision",
            "confidence": st.column_config.ProgressColumn(
                "Confidence",
                format="%.2f",
                min_value=0,
                max_value=1,
            ),
            "review_status": "Status"
        },
        hide_index=True
    )
    
    # Add bias alerts
    if bias_count > 0:
        st.warning(f"⚠️ {bias_count} decisions flagged for potential bias review")