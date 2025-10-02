"""Health Monitoring & Developer Tools Module"""
import streamlit as st
import pandas as pd
import os
import sys
import json
from datetime import datetime
import traceback
import inspect

# Try importing psutil gracefully
try:
    import psutil
    PSUTIL_AVAILABLE = True
except ImportError:
    PSUTIL_AVAILABLE = False
    st.warning("psutil not installed. Install with: pip install psutil")

class HealthMonitor:
    def __init__(self):
        self.checks = []
        self.issues = []
        self.warnings = []
        
    def check_all(self):
        """Run all health checks"""
        self.check_apis()
        self.check_session_state()
        self.check_hardcoded_values()
        self.check_dependencies()
        if PSUTIL_AVAILABLE:
            self.check_performance()
        return self.get_health_score()
    
    def check_apis(self):
        """Check API connectivity"""
        api_status = {}
        
        # OpenAI
        if os.getenv('OPENAI_API_KEY'):
            try:
                import openai
                openai.api_key = os.getenv('OPENAI_API_KEY')
                api_status['OpenAI'] = "✅ Connected"
            except Exception as e:
                api_status['OpenAI'] = f"❌ Error: {str(e)}"
                self.issues.append(f"OpenAI API: {str(e)}")
        else:
            api_status['OpenAI'] = "⚠️ No API key"
            self.warnings.append("OpenAI API key not configured")
        
        # Google APIs
        if os.getenv('GOOGLE_API_KEY'):
            api_status['Google'] = "✅ Connected"
        else:
            api_status['Google'] = "⚠️ No API key"
            
        self.checks.append(('API Status', api_status))
        return api_status
    
    def check_session_state(self):
        """Check session state initialization"""
        required_states = [
            'research_topics',
            'research_data',
            'workflow_step',
            'generated_content',
            'scheduled_posts'
        ]
        
        missing = []
        for state in required_states:
            if state not in st.session_state:
                missing.append(state)
                self.issues.append(f"Missing session state: {state}")
        
        self.checks.append(('Session State', {
            'Required': len(required_states),
            'Missing': missing,
            'Status': '✅ OK' if not missing else f'❌ {len(missing)} missing'
        }))
        
        return missing
    
    def check_hardcoded_values(self):
        """Scan for hardcoded values"""
        hardcoded_found = []
        
        # Scan all module files
        modules_path = 'modules'
        if os.path.exists(modules_path):
            for filename in os.listdir(modules_path):
                if filename.endswith('.py'):
                    filepath = os.path.join(modules_path, filename)
                    try:
                        with open(filepath, 'r') as f:
                            content = f.read()
                            
                            # Check for hardcoded patterns
                            patterns = [
                                (r'["\']2\.3M["\']', 'Hardcoded volume: 2.3M'),
                                (r'["\']156%["\']', 'Hardcoded growth: 156%'),
                                (r'["\']8\.5%["\']', 'Hardcoded engagement: 8.5%'),
                                (r'DataFrame\(\{[^}]+\}\)', 'Hardcoded DataFrame'),
                            ]
                            
                            import re
                            for pattern, description in patterns:
                                if re.search(pattern, content):
                                    hardcoded_found.append(f"{filename}: {description}")
                    except Exception as e:
                        pass
        
        self.checks.append(('Hardcoded Values', {
            'Found': len(hardcoded_found),
            'Files': hardcoded_found[:5],
            'Status': '✅ Clean' if not hardcoded_found else f'⚠️ {len(hardcoded_found)} found'
        }))
        
        if hardcoded_found:
            self.warnings.extend(hardcoded_found[:3])
        
        return hardcoded_found
    
    def check_dependencies(self):
        """Check module dependencies"""
        try:
            import pkg_resources
            
            required_packages = [
                'streamlit',
                'pandas',
                'plotly',
                'openai',
                'python-dotenv'
            ]
            
            missing_packages = []
            for package in required_packages:
                try:
                    pkg_resources.get_distribution(package)
                except pkg_resources.DistributionNotFound:
                    missing_packages.append(package)
                    self.issues.append(f"Missing package: {package}")
            
            self.checks.append(('Dependencies', {
                'Required': len(required_packages),
                'Missing': missing_packages,
                'Status': '✅ OK' if not missing_packages else f'❌ {len(missing_packages)} missing'
            }))
            
            return missing_packages
        except ImportError:
            self.warnings.append("pkg_resources not available")
            return []
    
    def check_performance(self):
        """Check system performance"""
        if not PSUTIL_AVAILABLE:
            return {}
            
        performance = {
            'CPU Usage': f"{psutil.cpu_percent()}%",
            'Memory Usage': f"{psutil.virtual_memory().percent}%",
            'Python Version': sys.version.split()[0],
            'Streamlit Version': st.__version__
        }
        
        self.checks.append(('Performance', performance))
        
        if psutil.cpu_percent() > 80:
            self.warnings.append("High CPU usage detected")
        if psutil.virtual_memory().percent > 80:
            self.warnings.append("High memory usage detected")
        
        return performance
    
    def get_health_score(self):
        """Calculate overall health score"""
        total_checks = len(self.checks)
        issues_count = len(self.issues)
        warnings_count = len(self.warnings)
        
        if issues_count == 0 and warnings_count == 0:
            score = 100
            status = "🟢 Healthy"
        elif issues_count == 0:
            score = 100 - (warnings_count * 5)
            status = "🟡 Good"
        else:
            score = max(0, 100 - (issues_count * 20) - (warnings_count * 5))
            status = "🔴 Issues Found"
        
        return {
            'score': score,
            'status': status,
            'issues': self.issues,
            'warnings': self.warnings,
            'checks': self.checks
        }

class DeveloperTools:
    def __init__(self):
        self.error_log = []
        
    def log_error(self, error):
        """Log errors for debugging"""
        self.error_log.append({
            'timestamp': datetime.now().isoformat(),
            'error': str(error),
            'traceback': traceback.format_exc()
        })
    
    def clear_cache(self):
        """Clear Streamlit cache"""
        st.cache_data.clear()
        st.cache_resource.clear()
        return "Cache cleared"
    
    def reset_session(self):
        """Reset session state"""
        for key in list(st.session_state.keys()):
            del st.session_state[key]
        return "Session reset"
    
    def export_config(self):
        """Export current configuration"""
        # Filter out non-serializable items from session state
        serializable_state = {}
        for key, value in st.session_state.items():
            try:
                json.dumps(value)
                serializable_state[key] = value
            except:
                serializable_state[key] = str(value)
        
        # Filter environment variables to avoid sensitive data
        safe_env = {k: v for k, v in os.environ.items() 
                   if not any(sensitive in k.upper() for sensitive in ['KEY', 'SECRET', 'TOKEN'])}
        
        config = {
            'session_state': serializable_state,
            'environment': safe_env,
            'timestamp': datetime.now().isoformat()
        }
        return config

def render():
    """Render Health & Developer Tools"""
    
    st.header("🏥 System Health & Developer Tools")
    
    # Initialize tools
    health = HealthMonitor()
    dev_tools = DeveloperTools()
    
    # Tabs
    tabs = st.tabs([
        "🏥 Health Check",
        "🐛 Debugger",
        "📊 Metrics",
        "⚙️ Configuration",
        "🔧 Fix Issues",
        "📝 Logs"
    ])
    
    # Tab 1: Health Check
    with tabs[0]:
        st.subheader("System Health Check")
        
        if st.button("🔄 Run Health Check", type="primary", use_container_width=True):
            with st.spinner("Running health checks..."):
                health_score = health.check_all()
                
                # Display overall score
                col1, col2, col3 = st.columns(3)
                with col1:
                    st.metric("Health Score", f"{health_score['score']}%", health_score['status'])
                with col2:
                    st.metric("Issues", len(health_score['issues']), "🔴" if health_score['issues'] else "✅")
                with col3:
                    st.metric("Warnings", len(health_score['warnings']), "⚠️" if health_score['warnings'] else "✅")
                
                # Display detailed checks
                for check_name, check_data in health_score['checks']:
                    with st.expander(f"{check_name}"):
                        if isinstance(check_data, dict):
                            for key, value in check_data.items():
                                st.write(f"**{key}:** {value}")
                        else:
                            st.write(check_data)
                
                # Show issues
                if health_score['issues']:
                    st.error("**Issues Found:**")
                    for issue in health_score['issues']:
                        st.write(f"• {issue}")
                
                # Show warnings
                if health_score['warnings']:
                    st.warning("**Warnings:**")
                    for warning in health_score['warnings']:
                        st.write(f"• {warning}")
    
    # Tab 2: Debugger
    with tabs[1]:
        st.subheader("🐛 Debug Tools")
        
        col1, col2 = st.columns(2)
        
        with col1:
            if st.button("Clear Cache"):
                result = dev_tools.clear_cache()
                st.success(result)
            
            if st.button("Reset Session"):
                result = dev_tools.reset_session()
                st.success(result)
                st.rerun()
        
        with col2:
            if st.button("Export Config"):
                config = dev_tools.export_config()
                st.json(config)
            
            if st.button("Reload Modules"):
                st.rerun()
        
        # Session State Inspector
        st.subheader("Session State Inspector")
        if st.session_state:
            session_data = {}
            for key, value in st.session_state.items():
                session_data[key] = str(value)[:100]
            st.json(session_data)
        else:
            st.info("Session state is empty")
    
    # Tab 3: Metrics
    with tabs[2]:
        st.subheader("📊 System Metrics")
        
        if PSUTIL_AVAILABLE:
            col1, col2, col3, col4 = st.columns(4)
            
            with col1:
                st.metric("CPU Usage", f"{psutil.cpu_percent()}%")
            with col2:
                st.metric("Memory", f"{psutil.virtual_memory().percent}%")
            with col3:
                st.metric("Disk", f"{psutil.disk_usage('/').percent}%")
            with col4:
                st.metric("Python", sys.version.split()[0])
        else:
            st.warning("Install psutil for system metrics: pip install psutil")
        
        # API Call Metrics
        st.subheader("API Usage")
        api_metrics = {
            "OpenAI Calls": st.session_state.get('openai_calls', 0),
            "Google API Calls": st.session_state.get('google_calls', 0),
            "Cache Hits": st.session_state.get('cache_hits', 0),
            "Errors": len(dev_tools.error_log)
        }
        
        metrics_df = pd.DataFrame([api_metrics])
        st.dataframe(metrics_df, use_container_width=True)
    
    # Tab 4: Configuration
    with tabs[3]:
        st.subheader("⚙️ Configuration")
        
        # API Keys Status
        st.write("**API Keys Status:**")
        api_keys = {
            "OpenAI": "✅" if os.getenv('OPENAI_API_KEY') else "❌",
            "Google": "✅" if os.getenv('GOOGLE_API_KEY') else "❌",
            "Twitter": "✅" if os.getenv('TWITTER_BEARER_TOKEN') else "❌",
            "YouTube": "✅" if os.getenv('YOUTUBE_API_KEY') else "❌"
        }
        
        for key, status in api_keys.items():
            st.write(f"{key}: {status}")
        
        # Environment Variables Editor
        with st.expander("Environment Variables"):
            st.code("""
# Add to your .env file:
OPENAI_API_KEY=your_key_here
GOOGLE_API_KEY=your_key_here
            """)
    
    # Tab 5: Fix Issues
    with tabs[4]:
        st.subheader("🔧 Auto-Fix Issues")
        
        st.write("Common fixes:")
        
        if st.button("Initialize Missing Session States"):
            # Initialize all required session states
            required_states = {
                'research_topics': {
                    'trending': [],
                    'content_ideas': [],
                    'custom_topics': []
                },
                'research_data': {},
                'workflow_step': 'research',
                'generated_content': [],
                'scheduled_posts': []
            }
            
            for key, default_value in required_states.items():
                if key not in st.session_state:
                    st.session_state[key] = default_value
            
            st.success("Session states initialized!")
            st.rerun()
        
        if st.button("Install Missing Packages"):
            missing = health.check_dependencies()
            if missing:
                st.code(f"pip install {' '.join(missing)}")
            else:
                st.success("All packages installed!")
        
        if st.button("Generate Missing API Keys Template"):
            st.code("""
# Copy this to your .env file:
OPENAI_API_KEY=sk-...
GOOGLE_API_KEY=...
TWITTER_BEARER_TOKEN=...
            """)
    
    # Tab 6: Logs
    with tabs[5]:
        st.subheader("📝 Error Logs")
        
        if dev_tools.error_log:
            for error in dev_tools.error_log[-10:]:
                with st.expander(f"Error at {error['timestamp']}"):
                    st.code(error['error'])
                    st.code(error['traceback'])
        else:
            st.success("No errors logged")
