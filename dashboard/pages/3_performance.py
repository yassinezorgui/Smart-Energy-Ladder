"""
Performance Analytics Page - Detailed performance analysis and insights
"""

import streamlit as st
import plotly.graph_objects as go
import plotly.express as px
import pandas as pd
import numpy as np
from datetime import datetime, timedelta

st.set_page_config(
    page_title="Performance Analytics - Smart Energy Lader",
    page_icon="⚡",
    layout="wide",
    initial_sidebar_state="expanded"
)

from utils.theme import apply_theme
apply_theme()

def generate_time_series_data(days=7):
    """Generate historical performance data."""
    timestamps = pd.date_range(
        start=datetime.now() - timedelta(days=days),
        end=datetime.now(),
        freq='1H'
    )
    
    data = {
        'timestamp': timestamps,
        'power_consumed': np.random.normal(45, 10, len(timestamps)),
        'power_saved': np.random.normal(8, 3, len(timestamps)),
        'efficiency': np.random.normal(0.85, 0.06, len(timestamps)),
        'utilization': np.random.normal(0.78, 0.08, len(timestamps)),
    }
    
    df = pd.DataFrame(data)
    df['power_consumed'] = df['power_consumed'].clip(20, 80)
    df['power_saved'] = df['power_saved'].clip(2, 15)
    df['efficiency'] = df['efficiency'].clip(0.65, 1.0)
    df['utilization'] = df['utilization'].clip(0.5, 1.0)
    
    return df

def main():
    st.title("Performance Analytics")
    st.markdown("Detailed analysis of system performance and optimization metrics")
    
    # Date range selector
    col1, col2 = st.columns(2)
    
    with col1:
        time_range = st.selectbox(
            "Select Time Range",
            ["Last 24 Hours", "Last 7 Days", "Last 30 Days", "Last 90 Days"]
        )
    
    with col2:
        granularity = st.selectbox(
            "Data Granularity",
            ["Hourly", "Daily", "Weekly"]
        )
    
    # Generate data based on selection
    days = 1 if time_range == "Last 24 Hours" else 7 if time_range == "Last 7 Days" else 30 if time_range == "Last 30 Days" else 90
    df = generate_time_series_data(days=days)
    
    # Main analytics charts
    st.markdown("## Energy Consumption Analysis")
    
    fig_energy = go.Figure()
    
    fig_energy.add_trace(go.Scatter(
        x=df['timestamp'],
        y=df['power_consumed'],
        mode='lines',
        name='Power Consumed',
        fill='tozeroy',
        line=dict(color='#E63946', width=2),
        fillcolor='rgba(230, 57, 70, 0.15)'
    ))
    
    fig_energy.add_trace(go.Scatter(
        x=df['timestamp'],
        y=df['power_saved'],
        mode='lines',
        name='Power Saved (AI)',
        fill='tozeroy',
        line=dict(color='#40916C', width=2),
        fillcolor='rgba(64, 145, 108, 0.15)'
    ))
    
    fig_energy.update_layout(
        hovermode='x unified',
        height=400,
        plot_bgcolor='#1a1a1a',
        paper_bgcolor='#0e1419',
        font=dict(color='#e8e8e8'),
        xaxis=dict(gridcolor='#404040'),
        yaxis=dict(gridcolor='#404040', title='Power (kW)'),
        legend=dict(x=0, y=1, bgcolor='rgba(26, 26, 26, 0.9)', borderwidth=1, bordercolor='#52B788')
    )
    
    st.plotly_chart(fig_energy, use_container_width=True)
    
    # Two-column performance metrics
    col1, col2 = st.columns(2)
    
    with col1:
        st.markdown("### System Efficiency Trend")
        
        fig_eff = go.Figure()
        fig_eff.add_trace(go.Scatter(
            x=df['timestamp'],
            y=df['efficiency'] * 100,
            mode='lines+markers',
            name='Efficiency',
            fill='tozeroy',
            line=dict(color='#52B788', width=2),
            marker=dict(size=4),
            fillcolor='rgba(82, 183, 136, 0.15)'
        ))
        
        fig_eff.update_layout(
            hovermode='x unified',
            height=350,
            plot_bgcolor='#1a1a1a',
            paper_bgcolor='#0e1419',
            font=dict(color='#e8e8e8'),
            xaxis=dict(gridcolor='#404040'),
            yaxis=dict(gridcolor='#404040', range=[60, 100], title='Efficiency (%)'),
            showlegend=False
        )
        
        st.plotly_chart(fig_eff, use_container_width=True)
    
    with col2:
        st.markdown("### Machine Utilization")
        
        fig_util = go.Figure()
        fig_util.add_trace(go.Scatter(
            x=df['timestamp'],
            y=df['utilization'] * 100,
            mode='lines+markers',
            name='Utilization',
            fill='tozeroy',
            line=dict(color='#2D6A4F', width=2),
            marker=dict(size=4),
            fillcolor='rgba(45, 106, 79, 0.15)'
        ))
        
        fig_util.update_layout(
            hovermode='x unified',
            height=350,
            plot_bgcolor='#1a1a1a',
            paper_bgcolor='#0e1419',
            font=dict(color='#e8e8e8'),
            xaxis=dict(gridcolor='#404040'),
            yaxis=dict(gridcolor='#404040', range=[40, 100], title='Utilization (%)'),
            showlegend=False
        )
        
        st.plotly_chart(fig_util, use_container_width=True)
    
    # Performance metrics summary
    st.markdown("## Performance Summary")
    
    metric_col1, metric_col2, metric_col3, metric_col4 = st.columns(4)
    
    with metric_col1:
        st.metric(
            "Avg Power Consumed",
            f"{df['power_consumed'].mean():.1f} kW",
            f"{(df['power_consumed'].iloc[-1] - df['power_consumed'].iloc[0]):.1f} kW vs period start",
            delta_color="inverse"
        )
    
    with metric_col2:
        st.metric(
            "Total Power Saved",
            f"{df['power_saved'].sum():.0f} kWh",
            f"₹{df['power_saved'].sum() * 8:.0f}",
        )
    
    with metric_col3:
        st.metric(
            "Avg Efficiency",
            f"{df['efficiency'].mean() * 100:.1f}%",
            f"{(df['efficiency'].iloc[-1] - df['efficiency'].iloc[0]) * 100:.1f}% vs period start"
        )
    
    with metric_col4:
        st.metric(
            "Avg Utilization",
            f"{df['utilization'].mean() * 100:.1f}%",
            f"{(df['utilization'].iloc[-1] - df['utilization'].iloc[0]) * 100:.1f}% vs period start"
        )
    
    # Comparison analysis
    st.markdown("## Performance Comparison")
    
    # Create comparison data
    periods = ['Period 1', 'Period 2', 'Period 3', 'Period 4']
    efficiency_scores = [82, 85, 87, 88]
    utilization_scores = [75, 76, 78, 79]
    power_saved_vals = [150, 165, 180, 195]
    
    comparison_col1, comparison_col2 = st.columns(2)
    
    with comparison_col1:
        fig_comp = go.Figure()
        
        fig_comp.add_trace(go.Bar(
            x=periods,
            y=efficiency_scores,
            name='Efficiency',
            marker_color='#52B788'
        ))
        
        fig_comp.add_trace(go.Bar(
            x=periods,
            y=utilization_scores,
            name='Utilization',
            marker_color='#40916C'
        ))
        
        fig_comp.update_layout(
            barmode='group',
            height=350,
            plot_bgcolor='#1a1a1a',
            paper_bgcolor='#0e1419',
            font=dict(color='#e8e8e8'),
            xaxis=dict(gridcolor='#404040'),
            yaxis=dict(gridcolor='#404040', title='Score (%)'),
            legend=dict(x=0, y=1, bgcolor='rgba(26, 26, 26, 0.9)', borderwidth=1, bordercolor='#52B788')
        )
        
        st.plotly_chart(fig_comp, use_container_width=True)
    
    with comparison_col2:
        fig_saved = go.Figure()
        
        fig_saved.add_trace(go.Bar(
            x=periods,
            y=power_saved_vals,
            marker_color='#2D6A4F',
            name='Power Saved'
        ))
        
        fig_saved.update_layout(
            height=350,
            plot_bgcolor='#1a1a1a',
            paper_bgcolor='#0e1419',
            font=dict(color='#e8e8e8'),
            xaxis=dict(gridcolor='#404040'),
            yaxis=dict(gridcolor='#404040', title='kWh Saved'),
            showlegend=False
        )
        
        st.plotly_chart(fig_saved, use_container_width=True)
    
    # Detailed statistics table
    st.markdown("## Hourly Statistics")
    
    stats_df = df.copy()
    stats_df['Hour'] = stats_df['timestamp'].dt.strftime('%Y-%m-%d %H:00')
    stats_df = stats_df[[
        'Hour',
        'power_consumed',
        'power_saved',
        'efficiency',
        'utilization'
    ]].rename(columns={
        'power_consumed': 'Power Consumed (kW)',
        'power_saved': 'Power Saved (kW)',
        'efficiency': 'Efficiency',
        'utilization': 'Utilization'
    })
    
    stats_df['Efficiency'] = (stats_df['Efficiency'] * 100).round(1).astype(str) + '%'
    stats_df['Utilization'] = (stats_df['Utilization'] * 100).round(1).astype(str) + '%'
    stats_df['Power Consumed (kW)'] = stats_df['Power Consumed (kW)'].round(2)
    stats_df['Power Saved (kW)'] = stats_df['Power Saved (kW)'].round(2)
    
    # Show last 24 entries
    st.dataframe(stats_df.tail(24), use_container_width=True, hide_index=True)

if __name__ == "__main__":
    main()
