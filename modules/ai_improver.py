import streamlit as st
import pandas as pd
from utils.supabase_helper import fetch_predictions, fetch_feedback

def render():
    st.header("💡 AI Content Improver")
    
    tabs = st.tabs(["📈 Performance Predictions", "🧠 Feedback & Improvements"])
    
    with tabs[0]:
        st.subheader("🔮 Engagement & Success Predictions")
        predictions = fetch_predictions()
        if predictions.empty:
            st.info("No predictions available yet.")
        else:
            st.dataframe(predictions, use_container_width=True)
    
    with tabs[1]:
        st.subheader("🧠 Feedback Dashboard")
        feedback = fetch_feedback()
        if feedback.empty:
            st.info("No feedback records yet.")
        else:
            st.dataframe(feedback, use_container_width=True)
