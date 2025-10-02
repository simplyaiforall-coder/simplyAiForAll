"""AI Content System - Main Application"""
import streamlit as st
from config.theme import apply_theme
from utils.workflow_manager import WorkflowManager

st.set_page_config(
    page_title="AI Content System",
    page_icon="🚀",
    layout="wide"
)

apply_theme()

# Import modules
from modules import (
    dashboard,
    research,
    content_generator,
    asset_creator,
    scheduler,
    automation,
    analytics,
    storage,
    ai_improver
)

# Initialize workflow
workflow = WorkflowManager()

# Header
col1, col2, col3 = st.columns([2, 3, 2])

with col1:
    st.markdown("""
    <h2 style='color: white; font-family: Inter, sans-serif;'>🚀 AI Content System</h2>
    """, unsafe_allow_html=True)

with col3:
    st.markdown("""
    <div style='text-align: right; color: #b0b0d0;'>
        System: 🟢 | Credits: $25.46<br>
        user@test.com
    </div>
    """, unsafe_allow_html=True)

# Add the workflow steps indicator at the top
st.markdown("<div style='margin: 20px 0;'>", unsafe_allow_html=True)
workflow.render_workflow_indicator()
st.markdown("</div>", unsafe_allow_html=True)

# Navigation tabs - without Health tab to avoid duplication
tabs = st.tabs([
    "📊 Dashboard",
    "🔍 Research", 
    "✍️ Generate",
    "🎨 Assets",
    "📅 Schedule",
    "🔁 Automation",
    "📈 Analytics",
    "📁 Storage",
    "💡 AI Improver"
])

# Render modules
with tabs[0]:
    dashboard.render()

with tabs[1]:
    research.render(workflow)

with tabs[2]:
    content_generator.render(workflow)

with tabs[3]:
    asset_creator.render(workflow)

with tabs[4]:
    scheduler.render(workflow)

with tabs[5]:
    automation.render()

with tabs[6]:
    analytics.render()

with tabs[7]:
    storage.render()

with tabs[8]:
    ai_improver.render()
