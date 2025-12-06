"""
Overview Page - Real-time metrics and key performance indicators
"""

import streamlit as st
import plotly.graph_objects as go
import pandas as pd
import numpy as np
from datetime import datetime, timedelta

# Page configuration
st.set_page_config(
    page_title="Overview - Smart Energy Lader",
    page_icon="⚡",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Apply custom styling
from utils.theme import apply_theme
apply_theme()

def generate_mock_data(duration_minutes=60):
    """Generate mock real-time data for demonstration."""
    timestamps = pd.date_range(
        start=datetime.now() - timedelta(minutes=duration_minutes),
        end=datetime.now(),
        freq='10s'
    )
    
    data = {
        'timestamp': timestamps,
        'power': np.random.normal(45, 8, len(timestamps)),
        'efficiency': np.random.normal(0.85, 0.05, len(timestamps)),
        'throughput': np.random.normal(800, 100, len(timestamps)),
        'ai_confidence': np.random.normal(0.92, 0.05, len(timestamps))
    }
    
    df = pd.DataFrame(data)
    df['power'] = df['power'].clip(20, 80)
    df['efficiency'] = df['efficiency'].clip(0.7, 1.0)
    df['throughput'] = df['throughput'].clip(500, 1000)
    df['ai_confidence'] = df['ai_confidence'].clip(0.75, 1.0)
    
    return df

def create_metric_card(label, value, delta, delta_color="normal"):
    """Create a custom metric card with styling."""
    col = st.columns(1)[0]
    with col:
        delta_text = f"{delta}" if delta else ""
        delta_symbol = "↑" if delta and delta[0] != '-' else "↓" if delta and delta[0] == '-' else ""
        
        st.markdown(f"""
        <div style='background: linear-gradient(135deg, #f0f9f7 0%, #ffffff 100%); 
                    border-left: 4px solid #40916C; 
                    padding: 20px; 
                    border-radius: 8px;
                    box-shadow: 0 2px 4px rgba(0,0,0,0.08);'>
            <p style='color: #555; font-size: 13px; margin: 0; font-weight: 500; text-transform: uppercase; letter-spacing: 0.5px;'>{label}</p>
            <h2 style='color: #2D6A4F; margin: 10px 0 5px 0; font-size: 32px; font-weight: 700;'>{value}</h2>
            <p style='color: {"#52B788" if not delta or "-" not in delta else "#E63946"}; font-size: 12px; margin: 0;'>{delta_symbol} {delta_text}</p>
        </div>
        """, unsafe_allow_html=True)

def main():
    st.title("Overview")
    st.markdown("Real-time system metrics and performance indicators")
    
    # Generate data
    df = generate_mock_data(duration_minutes=60)
    latest = df.iloc[-1]
    
    # Key Metrics Row
    st.markdown("## Key Metrics")
    col1, col2, col3, col4 = st.columns(4)
    
    with col1:
        st.metric("Current Power", f"{latest['power']:.1f} kW", "-12.3%", delta_color="inverse")
    
    with col2:
        st.metric("Energy Saved", f"$2,450", "+15%")
    
    with col3:
        st.metric("AI Confidence", f"{latest['ai_confidence']*100:.0f}%", "+4%")
    
    with col4:
        st.metric("System Efficiency", f"{latest['efficiency']*100:.1f}%", "-2.1%", delta_color="inverse")
    
    # Power consumption timeline
    st.markdown("## Power Consumption Trend")
    fig_power = go.Figure()
    fig_power.add_trace(go.Scatter(
        x=df['timestamp'],
        y=df['power'],
        mode='lines',
        name='Power (kW)',
        fill='tozeroy',
        line=dict(color='#40916C', width=3),
        fillcolor='rgba(64, 145, 108, 0.2)'
    ))
    fig_power.update_layout(
        hovermode='x unified',
        height=350,
        margin=dict(l=0, r=0, t=0, b=0),
        plot_bgcolor='#1a1a1a',
        paper_bgcolor='#0e1419',
        font=dict(color='#e8e8e8', family='Arial, sans-serif'),
        xaxis=dict(gridcolor='#404040'),
        yaxis=dict(gridcolor='#404040')
    )
    st.plotly_chart(fig_power, use_container_width=True)
    
    # Two-column metrics
    col1, col2 = st.columns(2)
    
    with col1:
        st.markdown("### System Efficiency")
        fig_eff = go.Figure()
        fig_eff.add_trace(go.Scatter(
            x=df['timestamp'],
            y=df['efficiency'] * 100,
            mode='lines',
            name='Efficiency (%)',
            fill='tozeroy',
            line=dict(color='#52B788', width=2),
            fillcolor='rgba(82, 183, 136, 0.2)'
        ))
        fig_eff.update_layout(
            hovermode='x unified',
            height=300,
            margin=dict(l=0, r=0, t=0, b=0),
            plot_bgcolor='#1a1a1a',
            paper_bgcolor='#0e1419',
            font=dict(color='#e8e8e8'),
            yaxis=dict(range=[70, 100], gridcolor='#404040'),
            xaxis=dict(gridcolor='#404040')
        )
        st.plotly_chart(fig_eff, use_container_width=True)
    
    with col2:
        st.markdown("### Throughput Performance")
        fig_tput = go.Figure()
        fig_tput.add_trace(go.Scatter(
            x=df['timestamp'],
            y=df['throughput'],
            mode='lines',
            name='Throughput (units/hr)',
            fill='tozeroy',
            line=dict(color='#2D6A4F', width=2),
            fillcolor='rgba(45, 106, 79, 0.2)'
        ))
        fig_tput.update_layout(
            hovermode='x unified',
            height=300,
            margin=dict(l=0, r=0, t=0, b=0),
            plot_bgcolor='#1a1a1a',
            paper_bgcolor='#0e1419',
            font=dict(color='#e8e8e8'),
            xaxis=dict(gridcolor='#404040'),
            yaxis=dict(gridcolor='#404040')
        )
        st.plotly_chart(fig_tput, use_container_width=True)
    
    # Statistics summary
    st.markdown("### Statistical Summary")
    
    stats_col1, stats_col2, stats_col3 = st.columns(3)
    
    with stats_col1:
        st.markdown("""
        **Power Statistics**
        - Average: {:.2f} kW
        - Minimum: {:.2f} kW  
        - Maximum: {:.2f} kW
        - Std Dev: {:.2f} kW
        """.format(
            df['power'].mean(),
            df['power'].min(),
            df['power'].max(),
            df['power'].std()
        ))
    
    with stats_col2:
        st.markdown("""
        **Efficiency Statistics**
        - Average: {:.1f}%
        - Minimum: {:.1f}%
        - Maximum: {:.1f}%
        """.format(
            df['efficiency'].mean() * 100,
            df['efficiency'].min() * 100,
            df['efficiency'].max() * 100
        ))
    
    with stats_col3:
        st.markdown("""
        **Throughput Statistics**
        - Average: {:.0f} units/hr
        - Total: {:.0f} units
        - Peak: {:.0f} units/hr
        """.format(
            df['throughput'].mean(),
            df['throughput'].sum(),
            df['throughput'].max()
        ))

if __name__ == "__main__":
    main()
