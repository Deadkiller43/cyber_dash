import streamlit as st
import pandas as pd
import plotly.graph_objects as go
from plotly.subplots import make_subplots
import time
import numpy as np
from modules.bias_monitor import display_bias_monitor

# Page config
st.set_page_config(
    page_title="AI Security Dashboard",
    page_icon="🛡️",
    layout="wide"
)

# Custom CSS for animations
st.markdown("""
    <style>
    @keyframes flash {
        0% { background-color: transparent; }
        50% { background-color: rgba(255, 0, 0, 0.2); }
        100% { background-color: transparent; }
    }
    .flash-alert {
        animation: flash 2s infinite;
        padding: 10px;
        border-radius: 5px;
    }
    .status-bar {
        height: 5px;
        background: linear-gradient(to right, #4CAF50, #4CAF50);
        width: 0%;
        transition: width 0.5s ease-in-out;
    }
    </style>
""", unsafe_allow_html=True)

# Read and process data
def generate_realtime_data(n_points=60):
    """Generate real-time network traffic data with anomalies"""
    current_time = pd.Timestamp.now()
    timestamps = pd.date_range(end=current_time, periods=n_points, freq='5S')
    
    # Generate base metrics
    data = pd.DataFrame({
        'timestamp': timestamps,
        'packets_per_sec': np.random.normal(500, 50, n_points),
        'bandwidth_mbps': np.random.normal(10, 2, n_points),
        'unique_ips': np.random.normal(50, 10, n_points)
    })
    
    # Generate random anomalies (20% of points)
    n_anomalies = int(n_points * 0.2)
    anomaly_indices = np.random.choice(n_points, n_anomalies, replace=False)
    data['is_attack'] = False
    data.loc[anomaly_indices, 'is_attack'] = True
    
    # Amplify metrics for anomaly points
    for idx in anomaly_indices:
        data.loc[idx, 'packets_per_sec'] *= np.random.uniform(3, 8)
        data.loc[idx, 'bandwidth_mbps'] *= np.random.uniform(2, 5)
        data.loc[idx, 'unique_ips'] *= np.random.uniform(0.2, 0.5)
    
    return data

@st.cache_data(ttl=5)  # Cache expires after 5 seconds
def load_data():
    return generate_realtime_data()

def update_time_axis(fig):
    """Update time axis formatting for graphs"""
    fig.update_xaxes(
        title="Time",
        tickformat='%H:%M:%S',
        tickangle=45,
        showgrid=True,
        gridwidth=1,
        gridcolor='rgba(211,211,211,0.5)',
        zeroline=False,
        tickfont=dict(color='black', size=10),
        title_font=dict(color='black', size=12)
    )
    return fig

dos_data = load_data()
attack_data = dos_data[dos_data['is_attack']]

# Simulated AI thinking animation
def ai_thinking():
    progress_text = "AI analyzing patterns..."
    progress_bar = st.progress(0, text=progress_text)
    for i in range(100):
        time.sleep(0.01)
        progress_bar.progress(i + 1, text=progress_text)
    progress_bar.empty()

# Header with real-time status
st.title("🤖 Enterprise AI Security Monitor")
col1, col2 = st.columns([3, 1])
with col1:
    st.markdown("""
        ### System Status
        Monitoring network patterns and AI decisions in real-time
    """)
with col2:
    st.markdown('<div class="status-bar"></div>', unsafe_allow_html=True)

# Metrics with animations
metrics_container = st.container()
with metrics_container:
    col1, col2, col3, col4 = st.columns(4)
    with col1:
        packets_metric = st.metric(
            "🔄 Packets/sec", 
            f"{dos_data['packets_per_sec'].mean():.0f}",
            f"{dos_data['packets_per_sec'].std():.0f} σ",
            delta_color="inverse"
        )
    with col2:
        bandwidth_metric = st.metric(
            "📊 Bandwidth", 
            f"{dos_data['bandwidth_mbps'].mean():.1f} Mbps",
            f"{dos_data['bandwidth_mbps'].std():.1f} σ",
            delta_color="inverse"
        )
    with col3:
        attack_duration = dos_data['is_attack'].sum() * 5 / 60
        st.metric(
            "⚠️ Attack Risk",
            f"{attack_duration:.1f} min",
            f"{dos_data['is_attack'].sum() / len(dos_data):.1%}"
        )
    with col4:
        ai_thinking()
        st.metric("🎯 AI Confidence", "0.82", "+0.03")

# Main visualization section
st.subheader("🔍 Real-time Security Analysis")

# Create two columns for graphs
left_col, right_col = st.columns(2)

# Network Traffic Graph
with left_col:
    traffic_fig = go.Figure()
    traffic_fig.add_trace(
        go.Scatter(
            x=dos_data['timestamp'],
            y=dos_data['packets_per_sec'],
            name="Network Traffic",
            line=dict(color="#1f77b4", width=2),
            mode='lines+markers',
            marker=dict(size=3)
        )
    )
    
    # Add anomaly markers
    attack_data = dos_data[dos_data['is_attack']]
    traffic_fig.add_trace(
        go.Scatter(
            x=attack_data['timestamp'],
            y=attack_data['packets_per_sec'],
            mode='markers',
            marker=dict(
                symbol='circle',
                size=12,
                color='red',
                line=dict(width=2, color='darkred')
            ),
            name='Anomaly'
        )
    )
    
    # Network Traffic Graph layout update
    traffic_fig.update_layout(
        title=dict(
            text="<b>Network Traffic Pattern</b>",
            font=dict(color='black', size=14)
        ),
        height=350,
        showlegend=True,
        plot_bgcolor='#f8f9fa',  # Light gray background
        paper_bgcolor='white',
        font=dict(color='black', size=12),
        margin=dict(l=40, r=20, t=40, b=20),
        legend=dict(
            font=dict(color='black'),
            bgcolor='rgba(255,255,255,0.8)'
        )
    )
    
    # For Network Traffic Graph, update the layout after traffic_fig.update_layout:
    traffic_fig.update_yaxes(
        showgrid=True,
        gridwidth=1,
        gridcolor='rgba(211,211,211,0.5)',
        zeroline=False,
        tickfont=dict(color='black', size=10),
        title_font=dict(color='black', size=12),
        title="Packets/sec"
    )

    update_time_axis(traffic_fig)

    st.plotly_chart(traffic_fig, use_container_width=True)

# Bandwidth Graph
with right_col:
    bandwidth_fig = go.Figure()
    bandwidth_fig.add_trace(
        go.Scatter(
            x=dos_data['timestamp'],
            y=dos_data['bandwidth_mbps'],
            name="Bandwidth",
            line=dict(color="#2ca02c", width=2),
            mode='lines+markers',
            marker=dict(size=3)
        )
    )
    
    bandwidth_fig.add_trace(
        go.Scatter(
            x=attack_data['timestamp'],
            y=attack_data['bandwidth_mbps'],
            mode='markers',
            marker=dict(
                symbol='circle',
                size=12,
                color='red',
                line=dict(width=2, color='darkred')
            ),
            name='Anomaly'
        )
    )
    
    # Bandwidth Graph layout update
    bandwidth_fig.update_layout(
        title=dict(
            text="<b>Bandwidth Utilization</b>",
            font=dict(color='black', size=14)
        ),
        height=350,
        showlegend=True,
        plot_bgcolor='#f8f9fa',  # Light gray background
        paper_bgcolor='white',
        font=dict(color='black', size=12),
        margin=dict(l=40, r=20, t=40, b=20),
        legend=dict(
            font=dict(color='black'),
            bgcolor='rgba(255,255,255,0.8)'
        )
    )
    
    # For Bandwidth Graph, update the layout after bandwidth_fig.update_layout:
    bandwidth_fig.update_yaxes(
        showgrid=True,
        gridwidth=1,
        gridcolor='rgba(211,211,211,0.5)',
        zeroline=False,
        tickfont=dict(color='black', size=10),
        title_font=dict(color='black', size=12),
        title="Mbps"
    )

    update_time_axis(bandwidth_fig)

    st.plotly_chart(bandwidth_fig, use_container_width=True)

# IP Distribution Graph (full width below)
ip_fig = go.Figure()
ip_fig.add_trace(
    go.Scatter(
        x=dos_data['timestamp'],
        y=dos_data['unique_ips'],
        name="Unique IPs",
        line=dict(color="#ff7f0e", width=2),
        mode='lines+markers',
        marker=dict(size=3)
    )
)

ip_fig.add_trace(
    go.Scatter(
        x=attack_data['timestamp'],
        y=attack_data['unique_ips'],
        mode='markers',
        marker=dict(
            symbol='circle',
            size=12,
            color='red',
            line=dict(width=2, color='darkred')
        ),
        name='Anomaly'
    )
)

# IP Distribution Graph layout update
ip_fig.update_layout(
    title=dict(
        text="<b>Source IP Distribution</b>",
        font=dict(color='black', size=14)
    ),
    height=300,
    showlegend=True,
    plot_bgcolor='#f8f9fa',  # Light gray background
    paper_bgcolor='white',
    font=dict(color='black', size=12),
    margin=dict(l=40, r=20, t=40, b=20),
    legend=dict(
        font=dict(color='black'),
        bgcolor='rgba(255,255,255,0.8)'
    )
)

ip_fig.update_xaxes(
    title="Time",
    tickformat='%H:%M:%S',
    tickangle=45,
    showgrid=True,
    gridwidth=1,
    gridcolor='rgba(211,211,211,0.5)',
    zeroline=False,
    tickfont=dict(color='black')
)

ip_fig.update_yaxes(
    showgrid=True,
    gridwidth=1,
    gridcolor='rgba(211,211,211,0.5)',
    zeroline=False,
    tickfont=dict(color='black'),
    title_font=dict(color='black', size=12)
)

update_time_axis(ip_fig)

st.plotly_chart(ip_fig, use_container_width=True)

# AI Bias Monitoring
st.markdown("---")
st.subheader("🎯 AI Bias Monitoring")
display_bias_monitor()

# Add real-time monitoring controls
col1, col2 = st.columns([2, 1])
with col1:
    st.markdown("### 🔄 Real-time Monitoring")
    log_container = st.container()
    with log_container:
        st.markdown("""
            ```
            [INFO] System monitoring active
            [ALERT] Anomaly detected in network traffic
            [INFO] AI bias check completed
            [INFO] Security scan in progress...
            ```
        """)
with col2:
    st.toggle("Auto Refresh", key="refresh")
    st.selectbox("📊 Time Window", ["1 min", "5 min", "15 min"], key="timerange")
    st.selectbox("🎯 Alert Threshold", ["Medium", "High", "Critical"], key="threshold")

if 'refresh' not in st.session_state:
    st.session_state.refresh = True

if st.session_state.refresh:
    time.sleep(5)  # Refresh every 5 seconds
    st.rerun()  # Using st.rerun() instead of st.experimental_rerun()
