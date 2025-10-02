"""Dynamic Configuration - No Hardcoded Values"""
import os
import json
from datetime import datetime

class DynamicConfig:
    def __init__(self):
        self.config_file = 'config/app_config.json'
        self.load_config()
    
    def load_config(self):
        """Load configuration from file or create default"""
        if os.path.exists(self.config_file):
            with open(self.config_file, 'r') as f:
                self.config = json.load(f)
        else:
            self.config = self.get_default_config()
            self.save_config()
    
    def get_default_config(self):
        """Default configuration - no hardcoded values"""
        return {
            'trending_topics': {
                'default': [],  # Will be populated from API
                'cache_duration': 3600,  # 1 hour
                'last_update': None
            },
            'engagement_rates': {
                'video': None,  # Will be calculated from real data
                'carousel': None,
                'post': None
            },
            'platform_metrics': {
                'last_update': None,
                'data': {}  # Will be populated from APIs
            },
            'ui_settings': {
                'theme': 'dark',
                'font_size': 14,
                'accent_color': '#4a9eff'
            }
        }
    
    def save_config(self):
        """Save configuration to file"""
        with open(self.config_file, 'w') as f:
            json.dump(self.config, f, indent=2)
    
    def get(self, key, default=None):
        """Get configuration value"""
        keys = key.split('.')
        value = self.config
        for k in keys:
            if k in value:
                value = value[k]
            else:
                return default
        return value if value is not None else default
    
    def set(self, key, value):
        """Set configuration value"""
        keys = key.split('.')
        config = self.config
        for k in keys[:-1]:
            if k not in config:
                config[k] = {}
            config = config[k]
        config[keys[-1]] = value
        self.save_config()
