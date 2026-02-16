"""Streamlit Dashboard"""

import streamlit as st
import plotly.graph_objects as go
import numpy as np
import pandas as pd
# import streamlit as st
# st.experimental_rerun()  # Not recommended for loops, but for button actions

# # Or, better:
# from streamlit_autorefresh import st_autorefresh
# st_autorefresh(interval=5000)  # Refresh every 5 seconds

st.set_page_config(page_title=" Smart Grid Dashboard", layout="wide")

st.title("⚡ Cognitive Smart Grid Dashboard")
st.markdown("AI-Driven Demand Response Optimization System")

# Sidebar
st.sidebar.title("Settings")
time_range = st.sidebar.slider("Hours to Display", 1, 168, 24)
refresh_rate = st.sidebar.selectbox("Refresh Rate", ["Real-time", "5 min", "15 min", "1 hour"])

# Main tabs
tab1, tab2, tab3, tab4, tab5 = st.tabs([
    "🔋 Live Monitoring",
    "📈 Forecasting",
    "🎯 Peak Detection",
    "🤖 RL Optimization",
    "🌱 Carbon Tracking"
])

# TAB 1: Live Monitoring
with tab1:
    st.header("Real-Time Grid Status")
    
    col1, col2, col3, col4 = st.columns(4)
    with col1:
        st.metric("Current Load", "580 kW", "+12 kW")
    with col2:
        st.metric("Peak Probability", "24%", "-3%")
    with col3:
        st.metric("Renewable %", "42%", "+5%")
    with col4:
        st.metric("Electricity Price", "$0.156/kWh", "-2%")
    
    # Live plot
    col1, col2 = st.columns(2)
    
    with col1:
        fig = go.Figure()
        hours = np.arange(24)
        load = 500 + 200*np.sin(hours*np.pi/12) + np.random.normal(0, 30, 24)
        fig.add_trace(go.Scatter(x=hours, y=load, mode='lines+markers', name='Load'))
        fig.update_layout(title="Load Profile (24h)", xaxis_title="Hour", yaxis_title="Load (kW)")
        st.plotly_chart(fig, use_container_width=True)
    
    with col2:
        fig = go.Figure()
        prices = np.array([0.08, 0.12, 0.20, 0.12, 0.08] * 5)[:24]
        colors = ['red' if p > 0.15 else'yellow' if p > 0.10 else 'green' for p in prices]
        fig.add_trace(go.Bar(x=hours, y=prices, marker_color=colors))
        fig.update_layout(title="Electricity Prices (24h)", xaxis_title="Hour", yaxis_title="Price ($/kWh)")
        st.plotly_chart(fig, use_container_width=True)

# TAB 2: Forecasting
with tab2:
    st.header("24-Hour Load Forecast")
    
    fig = go.Figure()
    hours = np.arange(24)
    forecast = 500 + 200*np.sin(hours*np.pi/12)
    uncertainty = 50
    
    fig.add_trace(go.Scatter(x=hours, y=forecast, name='Forecast', mode='lines'))
    fig.add_trace(go.Scatter(
        x=hours.tolist() + hours[::-1].tolist(),
        y=(forecast + uncertainty).tolist() + (forecast - uncertainty)[::-1].tolist(),
        fill='toself',
        name='Uncertainty',
        fillcolor='rgba(0,100,200,0.2)'
    ))
    
    fig.update_layout(
        title="Load Forecast with Uncertainty Bounds",
        xaxis_title="Hour",
        yaxis_title="Load (kW)",
        hovermode='x unified'
    )
    st.plotly_chart(fig, use_container_width=True)
    
    # Metrics
    col1, col2, col3 = st.columns(3)
    with col1:
        st.metric("MAPE", "2.8%", "✓ Excellent")
    with col2:
        st.metric("Model", "Ensemble", "LSTM + Transformer")
    with col3:
        st.metric("Confidence", "92.4%", "High")

# TAB 3: Peak Detection
with tab3:
    st.header("Peak Load Detection")
    
    col1, col2 = st.columns(2)
    
    with col1:
        st.metric("Risk Score", "0.45", "Moderate")
        
        detectors = {
            'Probabilistic': 0.42,
            'Isolation Forest': 0.48,
            'Autoencoder': 0.45
        }
        
        fig = go.Figure(data=[
            go.Bar(x=list(detectors.keys()), y=list(detectors.values()))
        ])
        fig.update_layout(title="Detector Ensemble", yaxis_title="Risk Score")
        st.plotly_chart(fig, use_container_width=True)
    
    with col2:
        metrics = {
            'Precision': 0.924,
            'Recall': 0.897,
            'F1-Score': 0.910
        }
        
        fig = go.Figure(data=[
            go.Indicator(
                mode="gauge+number",
                value=np.mean(list(metrics.values())) * 100,
                domain={'x': [0, 1], 'y': [0, 1]},
                title={'text': "Ensemble Performance"},
                gauge={
                    'axis': {'range': [0, 100]},
                    'bar': {'color': "darkblue"},
                    'steps': [
                        {'range': [0, 50], 'color': "lightgray"},
                        {'range': [50, 85], 'color': "gray"}],
                    'threshold': {
                        'line': {'color': "red", 'width': 4},
                        'thickness': 0.75,
                        'value': 90}}
            )
        ])
        st.plotly_chart(fig, use_container_width=True)

# TAB 4: RL Optimization
with tab4:
    st.header("🤖 RL Agent Recommendations")
    
    recommendations = {
        'HVAC': 'Shift to 19:00-21:00',
        'EV Charger': 'Start at 22:00 (off-peak)',
        'Water Heater': 'Turn off, use solar',
        'Pool Pump': 'Reduce speed by 30%'
    }
    
    for appliance, action in recommendations.items():
        st.info(f"**{appliance}**: {action}")
    
    col1, col2, col3, col4 = st.columns(4)
    with col1:
        st.metric("Peak Reduction", "18.3%", "+2.1%")
    with col2:
        st.metric("Cost Savings", "$2.45/day", "+$.30")
    with col3:
        st.metric("Carbon Reduction", "22.1%", "+3.2%")
    with col4:
        st.metric("Comfort Score", "94%", "High")

# TAB 5: Carbon Tracking
with tab5:
    st.header("🌱 Carbon Emissions Tracking")
    
    col1, col2 = st.columns(2)
    
    with col1:
        fig = go.Figure()
        hours = np.arange(24)
        carbon = 600 - 400*np.sin(hours*np.pi/24)
        fig.add_trace(go.Scatter(x=hours, y=carbon, fill='tozeroy', name='Carbon Intensity'))
        fig.update_layout(
            title="Grid Carbon Intensity",
            xaxis_title="Hour",
            yaxis_title="g CO2/kWh"
        )
        st.plotly_chart(fig, use_container_width=True)
    
    with col2:
        fig = go.Figure(data=[
            go.Pie(labels=['Solar', 'Wind', 'Hydro', 'Gas', 'Coal'],
                   values=[25, 18, 12, 30, 15])
        ])
        fig.update_layout(title="Energy Mix")
        st.plotly_chart(fig, use_container_width=True)
    
    col1, col2, col3 = st.columns(3)
    with col1:
        st.metric("Current Carbon", "389 g CO2/kWh", "↓ 8%")
    with col2:
        st.metric("Renewable %", "42%", "↑ 5%")
    with col3:
        st.metric("Clean Energy Target", "50%", "On track")

st.sidebar.markdown("---")
st.sidebar.markdown("Made with ⚡ by Smart Grid Team")
