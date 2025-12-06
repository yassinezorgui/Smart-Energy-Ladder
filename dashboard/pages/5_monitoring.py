"""
Machine Monitoring Page - Component health and maintenance tracking
"""

import streamlit as st
import plotly.graph_objects as go
import pandas as pd
import numpy as np

st.set_page_config(
    page_title="Machine Monitoring - Smart Energy Lader",
    page_icon="⚡",
    layout="wide",
    initial_sidebar_state="expanded"
)

from utils.theme import apply_theme
apply_theme()

def generate_component_health_data():
    """Generate component health metrics."""
    components = []
    
    # Conveyors
    for i in range(14):
        components.append({
            'Type': 'Conveyor',
            'ID': f'C{i+1}',
            'Status': 'Healthy' if np.random.random() > 0.1 else 'Warning',
            'Health': np.random.uniform(0.85, 1.0),
            'Temperature': np.random.uniform(45, 70),
            'Vibration': np.random.uniform(0.2, 0.8),
            'Power': np.random.uniform(0.8, 2.0),
            'Hours': np.random.randint(1000, 5000)
        })
    
    # Pushers
    for i in range(4):
        components.append({
            'Type': 'Pusher',
            'ID': f'P{i+1}',
            'Status': 'Healthy' if np.random.random() > 0.1 else 'Warning',
            'Health': np.random.uniform(0.80, 1.0),
            'Temperature': np.random.uniform(55, 75),
            'Vibration': np.random.uniform(0.3, 1.0),
            'Power': np.random.uniform(2.5, 4.0),
            'Hours': np.random.randint(500, 3000)
        })
    
    # Robots
    for i in range(3):
        components.append({
            'Type': 'Robot',
            'ID': f'R{i+1}',
            'Status': 'Healthy' if np.random.random() > 0.1 else 'Warning',
            'Health': np.random.uniform(0.82, 1.0),
            'Temperature': np.random.uniform(60, 80),
            'Vibration': np.random.uniform(0.1, 0.6),
            'Power': np.random.uniform(3.5, 5.0),
            'Hours': np.random.randint(800, 4000)
        })
    
    return pd.DataFrame(components)

def main():
    st.title("Machine Monitoring")
    st.markdown("Real-time component health and predictive maintenance insights")
    
    # Generate health data
    df_health = generate_component_health_data()
    
    # Overview metrics
    st.markdown("## System Health Overview")
    
    healthy_count = len(df_health[df_health['Status'] == 'Healthy'])
    warning_count = len(df_health[df_health['Status'] == 'Warning'])
    avg_health = df_health['Health'].mean() * 100
    
    col1, col2, col3, col4 = st.columns(4)
    
    with col1:
        st.metric("Healthy Components", healthy_count, f"of {len(df_health)}")
    
    with col2:
        st.metric("Components with Alerts", warning_count, "Monitoring")
    
    with col3:
        st.metric("Average Health Score", f"{avg_health:.1f}%", "System optimal")
    
    with col4:
        st.metric("Maintenance Due", "2 items", "Next 30 days")
    
    st.markdown("---")
    
    # Health distribution visualization
    st.markdown("## Component Health Distribution")
    
    col1, col2 = st.columns(2)
    
    with col1:
        # Health score histogram
        fig_health = go.Figure()
        
        fig_health.add_trace(go.Histogram(
            x=df_health['Health'] * 100,
            nbinsx=15,
            marker_color='#40916C',
            name='Health Score'
        ))
        
        fig_health.update_layout(
            xaxis_title='Health Score (%)',
            yaxis_title='Number of Components',
            height=350,
            plot_bgcolor='#1a1a1a',
            paper_bgcolor='#0e1419',
            font=dict(color='#e8e8e8'),
            xaxis=dict(gridcolor='#404040'),
            yaxis=dict(gridcolor='#404040'),
            showlegend=False
        )
        
        st.plotly_chart(fig_health, use_container_width=True)
    
    with col2:
        # Status breakdown pie chart
        status_counts = df_health['Status'].value_counts()
        
        fig_status = go.Figure(data=[go.Pie(
            labels=status_counts.index,
            values=status_counts.values,
            marker=dict(colors=['#40916C', '#E63946'])
        )])
        
        fig_status.update_layout(
            height=350,
            paper_bgcolor='#0e1419',
            font=dict(color='#e8e8e8')
        )
        
        st.plotly_chart(fig_status, use_container_width=True)
    
    st.markdown("---")
    
    # Filter and display detailed data
    st.markdown("## Component Details")
    
    filter_col1, filter_col2, filter_col3 = st.columns(3)
    
    with filter_col1:
        component_type = st.multiselect(
            "Component Type",
            df_health['Type'].unique(),
            default=df_health['Type'].unique().tolist()
        )
    
    with filter_col2:
        status_filter = st.selectbox(
            "Filter by Status",
            ["All", "Healthy", "Warning"]
        )
    
    with filter_col3:
        sort_by = st.selectbox(
            "Sort by",
            ["ID", "Health Score", "Temperature", "Power"]
        )
    
    # Apply filters
    df_filtered = df_health[df_health['Type'].isin(component_type)]
    
    if status_filter != "All":
        df_filtered = df_filtered[df_filtered['Status'] == status_filter]
    
    # Apply sorting
    if sort_by == "Health Score":
        df_filtered = df_filtered.sort_values('Health', ascending=False)
    elif sort_by == "Temperature":
        df_filtered = df_filtered.sort_values('Temperature', ascending=False)
    elif sort_by == "Power":
        df_filtered = df_filtered.sort_values('Power', ascending=False)
    
    # Format and display table
    df_display = df_filtered.copy()
    df_display['Health'] = (df_display['Health'] * 100).round(1).astype(str) + '%'
    df_display['Temperature'] = (df_display['Temperature']).round(1).astype(str) + 'C'
    df_display['Power'] = (df_display['Power']).round(2).astype(str) + ' kW'
    df_display['Vibration'] = (df_display['Vibration']).round(2)
    df_display['Hours'] = df_display['Hours'].astype(str)
    
    st.dataframe(
        df_display[[
            'Type', 'ID', 'Status', 'Health', 'Temperature', 'Vibration', 'Power', 'Hours'
        ]].rename(columns={'Hours': 'Operating Hours'}),
        use_container_width=True,
        hide_index=True
    )
    
    st.markdown("---")
    
    # Predictive maintenance
    st.markdown("## Predictive Maintenance")
    
    # Get components needing maintenance soon
    df_maintenance = df_health.copy()
    df_maintenance['Maintenance_Due'] = df_maintenance['Hours'] / 5000 * 100
    df_maintenance = df_maintenance[df_maintenance['Maintenance_Due'] > 75].sort_values('Maintenance_Due', ascending=False)
    
    if len(df_maintenance) > 0:
        st.warning(f"Maintenance recommended for {len(df_maintenance)} component(s)")
        
        maintenance_data = []
        for idx, row in df_maintenance.iterrows():
            due_percentage = (row['Hours'] / 5000) * 100
            hours_remaining = max(0, 5000 - row['Hours'])
            days_remaining = hours_remaining / 24  # Assuming 24h operation
            
            maintenance_data.append({
                'Component': f"{row['Type']} {row['ID']}",
                'Hours Used': f"{row['Hours']:.0f}h",
                'Maintenance %': f"{due_percentage:.1f}%",
                'Estimated Days': f"{days_remaining:.0f}d",
                'Recommended Action': 'Schedule maintenance' if due_percentage > 85 else 'Monitor closely'
            })
        
        df_maint_display = pd.DataFrame(maintenance_data)
        st.dataframe(df_maint_display, use_container_width=True, hide_index=True)
    else:
        st.success("All components are within normal maintenance schedules")
    
    st.markdown("---")
    
    # Temperature trends
    st.markdown("## Temperature Monitoring")
    
    col1, col2 = st.columns(2)
    
    with col1:
        # Temperature by component type
        avg_temp_by_type = df_health.groupby('Type')['Temperature'].mean()
        
        fig_temp = go.Figure()
        
        fig_temp.add_trace(go.Bar(
            x=avg_temp_by_type.index,
            y=avg_temp_by_type.values,
            marker_color=['#40916C', '#52B788', '#2D6A4F'],
            text=[f'{t:.1f}C' for t in avg_temp_by_type.values],
            textposition='outside'
        ))
        
        fig_temp.update_layout(
            title='Average Temperature by Component Type',
            yaxis_title='Temperature (C)',
            height=350,
            plot_bgcolor='#1a1a1a',
            paper_bgcolor='#0e1419',
            font=dict(color='#e8e8e8'),
            xaxis=dict(gridcolor='#404040'),
            yaxis=dict(gridcolor='#404040'),
            showlegend=False
        )
        
        st.plotly_chart(fig_temp, use_container_width=True)
    
    with col2:
        # Power consumption by component type
        avg_power_by_type = df_health.groupby('Type')['Power'].sum()
        
        fig_power = go.Figure()
        
        fig_power.add_trace(go.Bar(
            x=avg_power_by_type.index,
            y=avg_power_by_type.values,
            marker_color=['#2D6A4F', '#40916C', '#52B788'],
            text=[f'{p:.1f}kW' for p in avg_power_by_type.values],
            textposition='outside'
        ))
        
        fig_power.update_layout(
            title='Total Power Consumption by Component Type',
            yaxis_title='Power (kW)',
            height=350,
            plot_bgcolor='#1a1a1a',
            paper_bgcolor='#0e1419',
            font=dict(color='#e8e8e8'),
            xaxis=dict(gridcolor='#404040'),
            yaxis=dict(gridcolor='#404040'),
            showlegend=False
        )
        
        st.plotly_chart(fig_power, use_container_width=True)

if __name__ == "__main__":
    main()
