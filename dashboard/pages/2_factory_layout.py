"""
Factory Layout Page - Interactive visualization of factory components
"""

import streamlit as st
import plotly.graph_objects as go
import pandas as pd
import numpy as np

st.set_page_config(
    page_title="Factory Layout - Smart Energy Lader",
    page_icon="⚡",
    layout="wide",
    initial_sidebar_state="expanded"
)

from utils.theme import apply_theme
apply_theme()

def create_factory_layout_interactive():
    """Create interactive factory layout visualization."""
    fig = go.Figure()
    
    # Define colors for different component types
    conveyor_color = '#40916C'
    pusher_color = '#F4A261'
    robot_color = '#2D6A4F'
    
    # Add conveyors (14) - arranged in a grid pattern
    conveyor_y_positions = [0, 0.5, 1, 1.5, 2, 2.5, 3]
    conveyor_traces = []
    
    for i in range(14):
        y_pos = conveyor_y_positions[i % 7]
        x_start = (i // 7) * 5
        
        fig.add_trace(go.Scatter(
            x=[x_start, x_start + 4],
            y=[y_pos, y_pos],
            mode='lines+markers',
            name=f'Conveyor {i+1}',
            line=dict(color=conveyor_color, width=8),
            marker=dict(size=10, color=conveyor_color),
            hovertemplate='<b>Conveyor %{customdata}</b><br>Position: (%{x}, %{y})<extra></extra>',
            customdata=[f'{i+1}', f'{i+1}']
        ))
    
    # Add pushers (4)
    pusher_positions = [(2, 3.5, 'P1'), (7, 3.5, 'P2'), (2, 4.5, 'P3'), (7, 4.5, 'P4')]
    
    for x, y, label in pusher_positions:
        fig.add_trace(go.Scatter(
            x=[x],
            y=[y],
            mode='markers',
            name=label,
            marker=dict(size=25, color=pusher_color, symbol='square'),
            hovertemplate=f'<b>{label} (Pusher)</b><br>Status: Active<br>Power: 3.2 kW<extra></extra>'
        ))
    
    # Add robots (3)
    robot_positions = [(1.5, 5.5, 'R1'), (4.5, 5.5, 'R2'), (7.5, 5.5, 'R3')]
    
    for x, y, label in robot_positions:
        fig.add_trace(go.Scatter(
            x=[x],
            y=[y],
            mode='markers',
            name=label,
            marker=dict(size=28, color=robot_color, symbol='diamond'),
            hovertemplate=f'<b>{label} (Pick & Place Robot)</b><br>Status: Idle<br>Temperature: 65C<extra></extra>'
        ))
    
    fig.update_layout(
        title='Factory Layout - Component Distribution',
        xaxis_title='Position X',
        yaxis_title='Position Y',
        height=700,
        hovermode='closest',
        plot_bgcolor='#1a1a1a',
        paper_bgcolor='#0e1419',
        font=dict(color='#74C69D', family='Arial, sans-serif', size=12),
        xaxis=dict(gridcolor='#404040', zeroline=False),
        yaxis=dict(gridcolor='#404040', zeroline=False),
        showlegend=True,
        legend=dict(
            x=1.02,
            y=1,
            xanchor='left',
            yanchor='top',
            bgcolor='rgba(26, 26, 26, 0.9)',
            bordercolor='#52B788',
            borderwidth=1
        )
    )
    
    return fig

def create_component_status_table():
    """Create a status table for all components."""
    data = {
        'Component': [],
        'ID': [],
        'Status': [],
        'Power (kW)': [],
        'Temperature (C)': [],
        'Last Maintenance': []
    }
    
    # Conveyors
    for i in range(14):
        data['Component'].append('Conveyor')
        data['ID'].append(f'C{i+1}')
        data['Status'].append('Active' if np.random.random() > 0.1 else 'Idle')
        data['Power (kW)'].append(f'{np.random.uniform(0.8, 2.0):.2f}')
        data['Temperature (C)'].append(f'{np.random.uniform(45, 65):.0f}')
        data['Last Maintenance'].append('5 days ago')
    
    # Pushers
    for i in range(4):
        data['Component'].append('Pusher')
        data['ID'].append(f'P{i+1}')
        data['Status'].append('Active' if np.random.random() > 0.1 else 'Idle')
        data['Power (kW)'].append(f'{np.random.uniform(2.5, 4.0):.2f}')
        data['Temperature (C)'].append(f'{np.random.uniform(55, 75):.0f}')
        data['Last Maintenance'].append('3 days ago')
    
    # Robots
    for i in range(3):
        data['Component'].append('Robot')
        data['ID'].append(f'R{i+1}')
        data['Status'].append('Active' if np.random.random() > 0.1 else 'Idle')
        data['Power (kW)'].append(f'{np.random.uniform(3.5, 5.0):.2f}')
        data['Temperature (C)'].append(f'{np.random.uniform(60, 80):.0f}')
        data['Last Maintenance'].append('1 day ago')
    
    return pd.DataFrame(data)

def main():
    st.title("Factory Layout")
    st.markdown("Interactive visualization of factory I/O components and their status")
    
    # Interactive layout visualization
    st.markdown("## Component Distribution")
    fig = create_factory_layout_interactive()
    st.plotly_chart(fig, use_container_width=True)
    
    # Filter options
    st.markdown("## Component Details")
    
    col1, col2, col3 = st.columns(3)
    
    with col1:
        component_filter = st.multiselect(
            "Filter by Component Type",
            ["Conveyor", "Pusher", "Robot"],
            default=["Conveyor", "Pusher", "Robot"]
        )
    
    with col2:
        status_filter = st.selectbox(
            "Filter by Status",
            ["All", "Active", "Idle", "Alert"]
        )
    
    with col3:
        sort_by = st.selectbox(
            "Sort by",
            ["ID", "Power Consumption", "Temperature", "Status"]
        )
    
    # Component status table
    df_status = create_component_status_table()
    
    # Apply filters
    if component_filter:
        df_status = df_status[df_status['Component'].isin(component_filter)]
    
    if status_filter != "All":
        df_status = df_status[df_status['Status'] == status_filter]
    
    st.markdown("### All Components Status")
    st.dataframe(df_status, use_container_width=True, hide_index=True)
    
    # Component summary
    st.markdown("## Component Summary")
    
    summary_col1, summary_col2, summary_col3, summary_col4 = st.columns(4)
    
    with summary_col1:
        st.metric("Total Conveyors", "14", "All operational")
    
    with summary_col2:
        st.metric("Total Pushers", "4", "All operational")
    
    with summary_col3:
        st.metric("Total Robots", "3", "All operational")
    
    with summary_col4:
        st.metric("Overall Status", "Healthy", "0 alerts")

if __name__ == "__main__":
    main()
