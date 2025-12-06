"""
Theme utility - Apply consistent styling across all pages with dark mode support
"""

import streamlit as st

def apply_theme():
    """Apply custom theme styling with dark mode only."""
    
    # Always apply dark mode
    apply_dark_mode()



def apply_dark_mode():
    """Apply dark theme styling."""
    st.markdown("""
    <style>
    /* Dark Mode Theme */
    html, body, [data-testid="stAppViewContainer"] {
        background-color: #0e1419 !important;
        color: #e8e8e8 !important;
    }
    
    p, span, div, li, label, button, a {
        color: #e8e8e8 !important;
    }
    
    [data-testid="stHeader"] {
        background-color: #1a1a1a;
        border-bottom: 2px solid #404040;
    }
    
    [data-testid="stSidebar"] {
        background: linear-gradient(180deg, #1a2626 0%, #0e1419 100%);
        border-right: 2px solid #404040;
    }
    
    [data-testid="stSidebar"] p, [data-testid="stSidebar"] span, [data-testid="stSidebar"] div, [data-testid="stSidebar"] label {
        color: #e8e8e8 !important;
    }
    
    [data-testid="stSidebarNav"] a {
        color: #e8e8e8 !important;
    }
    
    [data-testid="stSidebarNav"] a:hover {
        background-color: rgba(82, 183, 136, 0.15) !important;
        color: #52B788 !important;
    }
    
    h1, h2, h3, h4, h5, h6 {
        color: #74C69D !important;
        font-weight: 700;
    }
    
    h1 {
        border-bottom: 3px solid #52B788;
    }
    
    h2 {
        color: #52B788 !important;
    }
    
    h3 {
        color: #74C69D !important;
    }
    
    [data-testid="metric-container"] {
        background: linear-gradient(135deg, #1a2626 0%, #1a1a1a 100%);
        border-left: 4px solid #52B788;
    }
    
    [data-testid="metric-container"] > div > span {
        color: #b0b0b0 !important;
    }
    
    [data-testid="metric-container"] > div:nth-child(2) {
        color: #74C69D !important;
    }
    
    .stButton > button {
        background: linear-gradient(135deg, #52B788 0%, #40916C 100%);
        color: white !important;
    }
    
    .stButton > button:hover {
        background: linear-gradient(135deg, #74C69D 0%, #52B788 100%) !important;
    }
    
    input[type="text"], input[type="number"], input[type="email"], input[type="password"], textarea, select {
        color: #e8e8e8 !important;
        background-color: #1a1a1a !important;
        border: 2px solid #404040 !important;
    }
    
    input:focus, textarea:focus {
        border-color: #52B788 !important;
        box-shadow: 0 0 0 3px rgba(82, 183, 136, 0.15) !important;
    }
    
    table thead {
        background-color: #1a2626;
        border-bottom: 2px solid #52B788;
    }
    
    table th {
        color: #74C69D !important;
        font-weight: 700;
    }
    
    table td {
        color: #e8e8e8 !important;
        border-bottom: 1px solid #404040;
    }
    
    .stAlert-success {
        background-color: rgba(6, 167, 125, 0.15) !important;
        border-left-color: #06A77D !important;
        color: #e8e8e8 !important;
    }
    
    .stAlert-warning {
        background-color: rgba(244, 162, 97, 0.15) !important;
        border-left-color: #F4A261 !important;
        color: #e8e8e8 !important;
    }
    
    .stAlert-error {
        background-color: rgba(255, 107, 107, 0.15) !important;
        border-left-color: #FF6B6B !important;
        color: #e8e8e8 !important;
    }
    
    .stAlert-info {
        background-color: rgba(82, 183, 136, 0.15) !important;
        border-left-color: #52B788 !important;
        color: #e8e8e8 !important;
    }
    
    hr {
        border-top: 2px solid #404040;
    }
    </style>
    """, unsafe_allow_html=True)
