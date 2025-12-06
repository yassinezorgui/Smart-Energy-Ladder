"""
AI Control Page - AI configuration and optimization settings
"""

import streamlit as st
import plotly.graph_objects as go
import pandas as pd
import numpy as np

st.set_page_config(
    page_title="AI Control - Smart Energy Lader",
    page_icon="⚡",
    layout="wide",
    initial_sidebar_state="expanded"
)

from utils.theme import apply_theme
apply_theme()

def main():
    st.title("AI Control & Optimization")
    st.markdown("Configure AI optimization parameters and view decision explanations")
    
    # AI System Status
    st.markdown("## System Status")
    
    col1, col2, col3, col4 = st.columns(4)
    
    with col1:
        st.metric("AI Status", "Online", "Connected")
    
    with col2:
        st.metric("Model Version", "v2.3.1", "Latest")
    
    with col3:
        st.metric("Uptime", "47 days", "Healthy")
    
    with col4:
        st.metric("Last Update", "2 hours ago", "Normal")
    
    # AI Configuration
    st.markdown("## AI Configuration")
    
    config_col1, config_col2 = st.columns(2)
    
    with config_col1:
        st.subheader("Optimization Settings")
        
        ai_enabled = st.toggle("Enable AI Optimization", value=True, key="ai_enabled")
        
        optimization_mode = st.radio(
            "Optimization Strategy",
            ["Energy Minimization", "Throughput Maximization", "Balanced", "Custom"],
            index=2
        )
        
        power_limit = st.slider(
            "Power Limit (kW)",
            min_value=20,
            max_value=100,
            value=60,
            step=5,
            help="Set the maximum acceptable power consumption"
        )
        
        prediction_horizon = st.select_slider(
            "Prediction Horizon",
            options=[5, 10, 15, 20, 30],
            value=15,
            help="Minutes into the future to predict"
        )
        
        learning_rate = st.slider(
            "Learning Rate",
            min_value=0.001,
            max_value=0.1,
            value=0.01,
            step=0.001,
            help="How quickly the model adapts to changes"
        )
        
        if st.button("Save Configuration", key="save_config"):
            st.success("Configuration saved successfully!")
    
    with config_col2:
        st.subheader("Advanced Parameters")
        
        exploration_rate = st.slider(
            "Exploration Rate",
            min_value=0.0,
            max_value=1.0,
            value=0.1,
            step=0.05,
            help="Balance between trying new actions and using best known"
        )
        
        memory_size = st.selectbox(
            "Experience Memory Size",
            [1000, 5000, 10000, 50000],
            index=2,
            help="Number of past experiences to learn from"
        )
        
        update_frequency = st.selectbox(
            "Model Update Frequency",
            ["Every Hour", "Every 6 Hours", "Daily", "Weekly"],
            index=0
        )
        
        confidence_threshold = st.slider(
            "Confidence Threshold",
            min_value=0.5,
            max_value=1.0,
            value=0.85,
            step=0.05,
            help="Minimum confidence required to apply recommendations"
        )
        
        max_action_change = st.slider(
            "Max Action Change",
            min_value=0.05,
            max_value=0.5,
            value=0.2,
            step=0.05,
            help="Maximum allowed change from current state"
        )
    
    st.markdown("---")
    
    # AI Decision Explanation
    st.markdown("## Current AI Decision")
    
    decision_col1, decision_col2 = st.columns(2)
    
    with decision_col1:
        st.subheader("Current Recommendation")
        
        st.markdown("""
        **Recommended Action Sequence:**
        1. Reduce conveyor speeds on lines 3, 7, 11 by 15%
        2. Delay pusher cycle on P2 by 30 seconds
        3. Shift robot R1 to idle mode for next 2 minutes
        
        **Expected Impact:**
        - Power Reduction: 8.5 kW
        - Efficiency Impact: +2.1%
        - Throughput Impact: -0.3%
        
        **Confidence Score: 94%**
        
        **Reasoning:**
        Current demand is lower than predicted. Reducing concurrent operations 
        on non-critical components will save significant energy without impacting 
        production targets.
        """)
    
    with decision_col2:
        st.subheader("Decision Confidence")
        
        # Confidence breakdown visualization
        confidence_factors = {
            'Data Quality': 0.92,
            'Model Certainty': 0.89,
            'Historical Accuracy': 0.96,
            'Real-time Conditions': 0.95,
            'Prediction Accuracy': 0.91
        }
        
        fig = go.Figure()
        
        fig.add_trace(go.Bar(
            y=list(confidence_factors.keys()),
            x=[v*100 for v in confidence_factors.values()],
            orientation='h',
            marker_color='#40916C',
            text=[f'{v*100:.0f}%' for v in confidence_factors.values()],
            textposition='outside'
        ))
        
        fig.update_layout(
            height=350,
            xaxis_title='Confidence Level (%)',
            xaxis=dict(range=[0, 105], gridcolor='#404040'),
            plot_bgcolor='#1a1a1a',
            paper_bgcolor='#0e1419',
            font=dict(color='#e8e8e8'),
            showlegend=False,
            margin=dict(l=150, r=50, t=20, b=50)
        )
        
        st.plotly_chart(fig, use_container_width=True)
    
    st.markdown("---")
    
    # Manual Overrides
    st.markdown("## Manual Control & Overrides")
    
    override_col1, override_col2, override_col3 = st.columns(3)
    
    with override_col1:
        if st.button("Apply AI Recommendation", key="apply_ai", use_container_width=True):
            st.success("AI recommendation applied!")
    
    with override_col2:
        if st.button("Manual Override", key="manual_override", use_container_width=True):
            st.info("Switched to manual control mode")
    
    with override_col3:
        if st.button("Reset to Default", key="reset_default", use_container_width=True):
            st.warning("System reset to default settings")
    
    st.markdown("---")
    
    # Model Performance History
    st.markdown("## Model Performance History")
    
    # Generate performance history data
    dates = pd.date_range(end=pd.Timestamp.now(), periods=30, freq='D')
    performance_data = {
        'Date': dates,
        'Accuracy': np.random.normal(0.88, 0.04, 30),
        'Precision': np.random.normal(0.86, 0.05, 30),
        'Recall': np.random.normal(0.85, 0.06, 30),
        'F1-Score': np.random.normal(0.86, 0.04, 30)
    }
    
    df_perf = pd.DataFrame(performance_data)
    df_perf['Accuracy'] = df_perf['Accuracy'].clip(0.7, 0.95)
    df_perf['Precision'] = df_perf['Precision'].clip(0.7, 0.95)
    df_perf['Recall'] = df_perf['Recall'].clip(0.7, 0.95)
    df_perf['F1-Score'] = df_perf['F1-Score'].clip(0.7, 0.95)
    
    fig_perf = go.Figure()
    
    fig_perf.add_trace(go.Scatter(
        x=df_perf['Date'],
        y=df_perf['Accuracy'] * 100,
        mode='lines+markers',
        name='Accuracy',
        line=dict(color='#2D6A4F', width=2),
        marker=dict(size=5)
    ))
    
    fig_perf.add_trace(go.Scatter(
        x=df_perf['Date'],
        y=df_perf['Precision'] * 100,
        mode='lines+markers',
        name='Precision',
        line=dict(color='#40916C', width=2),
        marker=dict(size=5)
    ))
    
    fig_perf.add_trace(go.Scatter(
        x=df_perf['Date'],
        y=df_perf['Recall'] * 100,
        mode='lines+markers',
        name='Recall',
        line=dict(color='#52B788', width=2),
        marker=dict(size=5)
    ))
    
    fig_perf.add_trace(go.Scatter(
        x=df_perf['Date'],
        y=df_perf['F1-Score'] * 100,
        mode='lines+markers',
        name='F1-Score',
        line=dict(color='#74C69D', width=2),
        marker=dict(size=5)
    ))
    
    fig_perf.update_layout(
        title='Model Performance Metrics (Last 30 Days)',
        xaxis_title='Date',
        yaxis_title='Score (%)',
        hovermode='x unified',
        height=400,
        plot_bgcolor='#1a1a1a',
        paper_bgcolor='#0e1419',
        font=dict(color='#e8e8e8'),
        xaxis=dict(gridcolor='#404040'),
        yaxis=dict(gridcolor='#404040', range=[70, 100]),
        legend=dict(x=0, y=1, bgcolor='rgba(26, 26, 26, 0.9)', borderwidth=1, bordercolor='#52B788')
    )
    
    st.plotly_chart(fig_perf, use_container_width=True)

if __name__ == "__main__":
    main()
