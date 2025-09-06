# 🛡️ AI Security Dashboard

A visually engaging, real-time dashboard for monitoring cybersecurity anomalies and responsible AI bias awareness. Built with Streamlit, Plotly, and pandas, this project simulates network activity, detects anomalies, and highlights AI decision bias in a professional, interactive interface.

## Features

- **Real-Time Network Monitoring:**  
  Simulates network traffic, bandwidth usage, and unique IPs with live-updating charts.
- **Anomaly Detection:**  
  Automatically flags spikes and irregularities in network metrics, highlighting attack periods.
- **Responsible AI / Bias Awareness:**  
  Displays recent AI decisions, flags potentially biased outcomes, and visualizes bias metrics with color-coded tables.
- **Professional Visualization:**  
  Modern layout, subtle backgrounds, clear color coding, and animated elements for clarity and impact.
- **Auto-Refresh:**  
  Dashboard updates every 5 seconds to simulate live data.
- **Customizable Controls:**  
  Adjust time window, alert thresholds, and auto-refresh from the sidebar.

## Demo

![Dashboard Screenshot](screenshot.png)

## Getting Started

### Prerequisites

- Python 3.8+
- [Streamlit](https://streamlit.io/)
- pandas
- numpy
- plotly

### Installation

```bash
pip install streamlit pandas numpy plotly
```

### Run the Dashboard

```bash
streamlit run app.py
```

## Project Structure

```
cyber_dash/
├── app.py                  # Main dashboard application
├── modules/
│   └── bias_monitor.py     # Responsible AI / Bias Awareness module
├── reports/
│   └── dos_attack_simulation_*.csv  # (Optional) Example CSVs for DoS data
├── README.md
```

## How It Works

- **Network Traffic Simulation:**  
  Generates synthetic time-series data for packets/sec, bandwidth, and unique IPs. Injects random anomalies to mimic attack scenarios.
- **Anomaly Visualization:**  
  Charts display normal and anomalous periods with clear markers (red circles) and professional backgrounds.
- **AI Bias Monitoring:**  
  Simulates AI decisions, flags bias, and shows review status in a color-coded table (red for bias, orange for safe).
- **Metrics Panel:**  
  Shows key stats: average packets/sec, bandwidth, attack risk (duration & %), and AI confidence.
- **Controls:**  
  Toggle auto-refresh, select time window, and set alert thresholds.

## Customization

- Adjust simulation parameters in `app.py` for different data volumes or anomaly rates.
- Modify bias detection logic in `modules/bias_monitor.py` for custom AI decision rules.

## License

MIT License

---

**Developed for cybersecurity and responsible AI demonstrations.**