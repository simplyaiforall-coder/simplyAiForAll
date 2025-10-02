"""Dashboard Module"""
import streamlit as st

def render():
    st.header("📊 Dashboard")
    
    col1, col2, col3, col4 = st.columns(4)
    
    with col1:
        st.metric("Content Created", "247", "↑ 12%")
    with col2:
        st.metric("Total Reach", "125.4K", "↑ 23%")
    with col3:
        st.metric("Engagement", "8.7%", "↑ 2.1%")
    with col4:
        st.metric("Published", "229", "↑ 8%")
    
    st.success("Dashboard is working!")
