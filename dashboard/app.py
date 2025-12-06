"""
Smart Energy Lader - Main Dashboard
Multi-page industrial energy optimization platform
"""

import streamlit as st

# Page configuration
st.set_page_config(
    page_title="Smart Energy Lader Dashboard",
    page_icon="⚡",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Apply theme
from utils.theme import apply_theme
apply_theme()

def main():
    """Main dashboard page with introduction."""
    
    st.title("Smart Energy Lader")
    st.markdown("AI-Powered Industrial Energy Optimization Platform")
    
    st.markdown("---")
    
    # Welcome section
    st.markdown("""
    ## Welcome to Smart Energy Lader
    
    A comprehensive industrial energy management system designed to optimize factory operations
    through intelligent AI-driven decision making and real-time monitoring.
    """)
    
    # Quick stats
    st.markdown("## System Overview")
    
    col1, col2, col3, col4 = st.columns(4)
    
    with col1:
        st.metric("Monitored Components", "21", "14 Conveyors, 4 Pushers, 3 Robots")
    
    with col2:
        st.metric("Energy Savings", "18%", "vs baseline operations")
    
    with col3:
        st.metric("System Uptime", "99.8%", "Highly reliable")
    
    with col4:
        st.metric("AI Confidence", "92%", "Decision accuracy")
    
    st.markdown("---")
    
    # Feature overview
    st.markdown("## Dashboard Features")
    
    feature_col1, feature_col2 = st.columns(2)
    
    with feature_col1:
        st.markdown("""
        ### Overview
        Real-time system metrics and key performance indicators at a glance.
        Monitor power consumption, efficiency, throughput, and AI confidence scores.
        
        ### Factory Layout
        Interactive visualization of all factory components with detailed status information.
        Track individual machine health, temperature, and performance metrics.
        
        ### Performance Analytics
        In-depth analysis of historical performance data with trend analysis.
        Compare periods, identify patterns, and optimize operations.
        """)
    
    with feature_col2:
        st.markdown("""
        ### AI Control
        Configure AI optimization parameters and review AI decision explanations.
        Fine-tune learning rates, exploration strategies, and confidence thresholds.
        Apply or override AI recommendations with full transparency.
        
        ### Machine Monitoring
        Predictive maintenance insights and component health tracking.
        Monitor temperatures, vibration, power consumption, and maintenance schedules.
        Receive alerts for components requiring attention.
        """)
    
    st.markdown("---")
    
    # Getting started
    st.markdown("## Getting Started")
    
    st.markdown("""
    1. **Overview** - Start with the Overview page to see current system status
    2. **Factory Layout** - Explore the Factory Layout to understand component distribution
    3. **Performance Analytics** - Dive into detailed performance trends and analysis
    4. **AI Control** - Review and customize AI optimization settings
    5. **Machine Monitoring** - Check component health and maintenance schedules
    
    Use the navigation menu on the left to switch between pages.
    """)
    
    st.markdown("---")
    
    # System information
    col_info1, col_info2 = st.columns(2)
    
    with col_info1:
        st.markdown("""
        ### System Details
        - **Platform**: Smart Energy Lader v2.3.1
        - **Status**: Operational
        - **Last Update**: 2 hours ago
        - **Data Refresh**: Every 10 seconds
        """)
    
    with col_info2:
        st.markdown("""
        ### Quick Links
        - Documentation
        - System Settings
        - User Preferences
        - Help & Support
        """)
    
    st.markdown("---")
    
    # Footer
    st.markdown("""
    <div style='text-align: center; color: #999; font-size: 12px; padding: 20px;'>
    Smart Energy Lader | Industrial Energy Optimization Platform
    <br>
    Powered by AI and Real-time Data Analytics
    </div>
    """, unsafe_allow_html=True)

if __name__ == "__main__":
    main()
