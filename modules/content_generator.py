"""Content Generator Module"""
import streamlit as st

def render(workflow=None):
    st.header("✍️ Content Generator")
    
    prompt = st.text_area("Content Prompt", placeholder="Describe what you want to create...")
    
    if st.button("Generate", type="primary"):
        st.success("Content generated!")
