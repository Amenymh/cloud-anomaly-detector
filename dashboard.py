import streamlit as st
import requests
import time
import pandas as pd
import plotly.graph_objects as go
from datetime import datetime

st.set_page_config(
    page_title="Cloud Anomaly Detector",
    page_icon="",
    layout="wide"
)

st.markdown("""
    <style>
        @import url('https://fonts.googleapis.com/css2?family=Inter:wght@300;400;600&display=swap');
        
        html, body, [class*="css"] {
            font-family: 'Inter', sans-serif;
        }
        
        .main-title {
            font-size: 2rem;
            font-weight: 600;
            color: #FFFFFF;
            letter-spacing: -0.5px;
            margin-bottom: 0.2rem;
        }
        
        .subtitle {
            font-size: 0.9rem;
            color: #8B8FA8;
            margin-bottom: 2rem;
            font-weight: 300;
        }
        
        .metric-card {
            background: #1E1E2E;
            border: 1px solid #2A2A3E;
            border-radius: 12px;
            padding: 1.2rem 1.5rem;
            margin-bottom: 1rem;
        }
        
        .metric-label {
            font-size: 0.75rem;
            color: #8B8FA8;
            text-transform: uppercase;
            letter-spacing: 1px;
            font-weight: 400;
        }
        
        .metric-value {
            font-size: 2rem;
            font-weight: 600;
            color: #FFFFFF;
            margin-top: 0.3rem;
        }
        
        .status-normal {
            background: #0D2B1D;
            border: 1px solid #1A5C3A;
            color: #4ADE80;
            padding: 0.6rem 1.2rem;
            border-radius: 8px;
            font-size: 0.85rem;
            font-weight: 400;
            text-align: center;
        }
        
        .status-anomaly {
            background: #2B0D0D;
            border: 1px solid #5C1A1A;
            color: #F87171;
            padding: 0.6rem 1.2rem;
            border-radius: 8px;
            font-size: 0.85rem;
            font-weight: 400;
            text-align: center;
        }
        
        .status-collecting {
            background: #0D1A2B;
            border: 1px solid #1A3A5C;
            color: #60A5FA;
            padding: 0.6rem 1.2rem;
            border-radius: 8px;
            font-size: 0.85rem;
            font-weight: 400;
            text-align: center;
        }

        .divider {
            border: none;
            border-top: 1px solid #2A2A3E;
            margin: 1.5rem 0;
        }

        .caption {
            font-size: 0.75rem;
            color: #8B8FA8;
            font-weight: 300;
            margin-top: 0.5rem;
        }
    </style>
""", unsafe_allow_html=True)

st.markdown('<p class="main-title">Cloud Anomaly Detector</p>', unsafe_allow_html=True)
st.markdown('<p class="subtitle">Infrastructure monitoring with ML-based anomaly detection</p>', unsafe_allow_html=True)
st.markdown('<hr class="divider">', unsafe_allow_html=True)

API_URL = "http://localhost:8000"

if "metrics_history" not in st.session_state:
    st.session_state.metrics_history = []

placeholder = st.empty()

while True:
    try:
        response = requests.get(f"{API_URL}/metrics", timeout=5)
        data = response.json()
        metrics = data["metrics"]
        prediction = data["prediction"]

        st.session_state.metrics_history.append({
            "time": datetime.now().strftime("%H:%M:%S"),
            "cpu": metrics["cpu_percent"],
            "ram": metrics["ram_percent"],
            "disk": metrics["disk_percent"],
            "anomaly": prediction["anomaly"] if prediction else False
        })

        if len(st.session_state.metrics_history) > 50:
            st.session_state.metrics_history.pop(0)

        df = pd.DataFrame(st.session_state.metrics_history)

        with placeholder.container():
            col1, col2, col3, col4 = st.columns(4)

            with col1:
                st.markdown(f"""
                    <div class="metric-card">
                        <div class="metric-label">CPU Usage</div>
                        <div class="metric-value">{metrics['cpu_percent']}%</div>
                    </div>
                """, unsafe_allow_html=True)

            with col2:
                st.markdown(f"""
                    <div class="metric-card">
                        <div class="metric-label">Memory Usage</div>
                        <div class="metric-value">{metrics['ram_percent']}%</div>
                    </div>
                """, unsafe_allow_html=True)

            with col3:
                st.markdown(f"""
                    <div class="metric-card">
                        <div class="metric-label">Disk Usage</div>
                        <div class="metric-value">{metrics['disk_percent']}%</div>
                    </div>
                """, unsafe_allow_html=True)

            with col4:
                if prediction is None:
                    st.markdown('<div class="metric-card"><div class="metric-label">System Status</div><br><div class="status-collecting">Collecting data...</div></div>', unsafe_allow_html=True)
                elif prediction["anomaly"]:
                    st.markdown('<div class="metric-card"><div class="metric-label">System Status</div><br><div class="status-anomaly">Anomaly detected</div></div>', unsafe_allow_html=True)
                elif prediction["status"] == "collecting":
                    st.markdown('<div class="metric-card"><div class="metric-label">System Status</div><br><div class="status-collecting">Collecting data...</div></div>', unsafe_allow_html=True)
                else:
                    st.markdown('<div class="metric-card"><div class="metric-label">System Status</div><br><div class="status-normal">System nominal</div></div>', unsafe_allow_html=True)

            st.markdown('<hr class="divider">', unsafe_allow_html=True)

            if len(df) > 1:
                fig = go.Figure()

                fig.add_trace(go.Scatter(
                    x=df["time"], y=df["cpu"],
                    name="CPU", line=dict(color="#60A5FA", width=2),
                    fill='tozeroy', fillcolor='rgba(96, 165, 250, 0.05)'
                ))
                fig.add_trace(go.Scatter(
                    x=df["time"], y=df["ram"],
                    name="Memory", line=dict(color="#4ADE80", width=2),
                    fill='tozeroy', fillcolor='rgba(74, 222, 128, 0.05)'
                ))
                fig.add_trace(go.Scatter(
                    x=df["time"], y=df["disk"],
                    name="Disk", line=dict(color="#FBBF24", width=2),
                    fill='tozeroy', fillcolor='rgba(251, 191, 36, 0.05)'
                ))

                anomalies = df[df["anomaly"] == True]
                if not anomalies.empty:
                    fig.add_trace(go.Scatter(
                        x=anomalies["time"],
                        y=anomalies["cpu"],
                        mode="markers",
                        marker=dict(color="#F87171", size=10, symbol="circle"),
                        name="Anomaly"
                    ))

                fig.update_layout(
                    plot_bgcolor='#0E0E1A',
                    paper_bgcolor='#0E0E1A',
                    font=dict(family="Inter", color="#8B8FA8", size=12),
                    title=dict(
                        text="System Metrics — Real Time",
                        font=dict(size=14, color="#FFFFFF", family="Inter"),
                        x=0
                    ),
                    xaxis=dict(
                        gridcolor='#2A2A3E',
                        showline=False,
                        tickfont=dict(color="#8B8FA8")
                    ),
                    yaxis=dict(
                        gridcolor='#2A2A3E',
                        showline=False,
                        tickfont=dict(color="#8B8FA8"),
                        title=dict(
                            text="Percentage (%)",
                            font=dict(color="#8B8FA8")
                        )
                    ),
                    legend=dict(
                        bgcolor='#1E1E2E',
                        bordercolor='#2A2A3E',
                        borderwidth=1,
                        font=dict(color="#8B8FA8")
                    ),
                    height=380,
                    margin=dict(l=0, r=0, t=40, b=0)
                )
                st.plotly_chart(fig, use_container_width=True)

            if prediction:
                st.markdown(
                    f'<p class="caption">Anomaly score: {prediction["score"]} &nbsp;|&nbsp; Model status: {prediction["status"]} &nbsp;|&nbsp; Last update: {metrics["timestamp"][:19]}</p>',
                    unsafe_allow_html=True
                )

    except Exception as e:
        st.error(f"API unreachable: {e}")

    time.sleep(3)
    st.rerun()