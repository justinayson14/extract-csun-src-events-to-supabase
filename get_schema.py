import os
import sys
from supabase import create_client, Client

url = os.environ.get("SUPABASE_URL")
key = os.environ.get("SUPABASE_KEY")

supabase: Client = create_client(url, key)
try:
    response = supabase.table("Event").select("*").limit(1).execute()
    print("Schema Columns:")
    if response.data:
        print(response.data[0].keys())
    else:
        print("Table empty, unable to fetch schema easily without postgres module.")
except Exception as e:
    print("Error:", e)
