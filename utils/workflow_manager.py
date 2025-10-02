"""Workflow Manager - Dynamic Configuration"""
import streamlit as st

class WorkflowManager:
    def __init__(self, config):
        self.config = config
        if 'workflow_step' not in st.session_state:
            st.session_state.workflow_step = 'research'
    
    def render_workflow_indicator(self):
        """Render workflow with dynamic steps from config"""
        steps = self.config.get_workflow_steps()
        
        if not steps:
            return
        
        cols = st.columns(len(steps))
        
        for col, step in zip(cols, steps):
            with col:
                is_active = st.session_state.workflow_step == step['key']
                
                if is_active:
                    st.markdown(f"""
                    <div style='text-align: center; padding: 10px; 
                         background: rgba(74, 158, 255, 0.2); 
                         border-radius: 10px; border: 2px solid #4a9eff;'>
                        <div style='font-size: 24px;'>{step['icon']}</div>
                        <div style='color: #4a9eff; font-weight: 600;'>{step['title']}</div>
                        <div style='font-size: 11px; color: #b0b0d0;'>{step['desc']}</div>
                    </div>
                    """, unsafe_allow_html=True)
                else:
                    st.markdown(f"""
                    <div style='text-align: center; padding: 10px; opacity: 0.5;'>
                        <div style='font-size: 20px;'>{step['icon']}</div>
                        <div style='font-size: 13px;'>{step['title']}</div>
                    </div>
                    """, unsafe_allow_html=True)
    
    def set_step(self, step_key: str):
        """Set current workflow step"""
        st.session_state.workflow_step = step_key
    
    def get_current_step(self):
        """Get current workflow step"""
        return st.session_state.workflow_step
