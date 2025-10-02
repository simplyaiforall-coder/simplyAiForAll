"""Theme configuration with improved fonts"""
import streamlit as st

def apply_theme():
    """Apply dark theme with better typography"""
    st.markdown("""
    <style>
        @import url('https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700&display=swap');
        
        .stApp {
            background: linear-gradient(180deg, #0f0f1e 0%, #1a1a2e 100%);
            font-family: 'Inter', -apple-system, BlinkMacSystemFont, sans-serif;
        }
        
        /* Better text readability */
        .stMarkdown, p, span, div {
            font-family: 'Inter', sans-serif !important;
            color: #e8e8e8 !important;
            font-size: 14px !important;
            line-height: 1.6 !important;
        }
        
        h1, h2, h3, h4, h5, h6 {
            color: #ffffff !important;
            font-family: 'Inter', sans-serif !important;
            font-weight: 600 !important;
        }
        
        /* Tab styling to match screenshot */
        .stTabs [data-baseweb="tab-list"] {
            gap: 2px;
            background-color: transparent;
        }
        
        .stTabs [data-baseweb="tab"] {
            background-color: rgba(40, 40, 70, 0.3);
            color: #b0b0d0 !important;
            font-size: 13px !important;
            font-weight: 500 !important;
            font-family: 'Inter', sans-serif !important;
            padding: 8px 16px;
            border-radius: 8px 8px 0 0;
        }
        
        .stTabs [aria-selected="true"] {
            background-color: rgba(74, 158, 255, 0.2);
            color: #ffffff !important;
            border-bottom: 2px solid #4a9eff;
        }
        
        /* Select boxes */
        .stSelectbox > label {
            color: #ffffff !important;
            font-size: 14px !important;
            font-weight: 500 !important;
            font-family: 'Inter', sans-serif !important;
        }
        
        .stSelectbox > div > div {
            background-color: rgba(40, 40, 70, 0.5) !important;
            color: #ffffff !important;
            border: 1px solid rgba(74, 158, 255, 0.3) !important;
        }
        
        /* Workflow step cards */
        .workflow-step {
            background: rgba(40, 40, 70, 0.4);
            border: 1px solid rgba(255, 255, 255, 0.1);
            border-radius: 12px;
            padding: 15px;
            text-align: center;
        }
        
        .workflow-step.active {
            background: rgba(74, 158, 255, 0.2);
            border: 2px solid #4a9eff;
        }
        
        /* Buttons */
        .stButton > button {
            background: linear-gradient(90deg, #4a9eff 0%, #0066ff 100%);
            color: white !important;
            border: none;
            border-radius: 8px;
            font-family: 'Inter', sans-serif !important;
            font-weight: 600;
            padding: 10px 20px;
        }
        
        /* Error message styling */
        .stAlert {
            background-color: rgba(255, 75, 75, 0.1);
            border: 1px solid rgba(255, 75, 75, 0.3);
            color: #ff9999;
        }
    </style>
    """, unsafe_allow_html=True)
