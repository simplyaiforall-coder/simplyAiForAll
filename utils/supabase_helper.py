import pandas as pd
from supabase import create_client
from config.settings import Config

supabase = create_client(Config.SUPABASE_URL, Config.SUPABASE_KEY)

def fetch_predictions():
    try:
        res = supabase.table("content_predictions").select("*").execute()
        return pd.DataFrame(res.data) if res.data else pd.DataFrame()
    except Exception as e:
        return pd.DataFrame()

def fetch_feedback():
    try:
        res = supabase.table("content_feedback").select("*").execute()
        return pd.DataFrame(res.data) if res.data else pd.DataFrame()
    except Exception as e:
        return pd.DataFrame()
