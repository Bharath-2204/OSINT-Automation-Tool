# Example: function to load API keys from environment, handle retries, etc.
import os
import requests

def get_api_key(name):
    key = os.getenv(name)
    if not key:
        raise Exception(f"API key {name} not found in environment variables")
    return key

def http_get(url, headers=None, params=None):
    try:
        r = requests.get(url, headers=headers, params=params)
        r.raise_for_status()
        return r.json()
    except requests.HTTPError as e:
        print(f"HTTP error: {e}")
        return None
