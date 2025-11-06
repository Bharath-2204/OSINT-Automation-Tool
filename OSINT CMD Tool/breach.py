import requests
import base64
import http.client
import json
from urllib.parse import quote

def check_breach(username, api_key, api_secret):
    print(f"Checking breaches for {username} on Enzoic")
    url = "https://api.enzoic.com/v1/exposures-for-usernames"
    params = {
        "usernames": username,
        "includeExposureDetails": 1,
        "startDate": "2008-07-01",
        "endDate": "2023-07-01"
    }

    auth_str = f"{api_key}:{api_secret}"
    b64_auth_str = base64.b64encode(auth_str.encode()).decode()
    headers = {
        "Authorization": f"Basic {b64_auth_str}",
        "Accept": "*/*"
    }

    try:
        response = requests.get(url, params=params, headers=headers)
        if response.status_code == 200:
            data = response.json()
            if isinstance(data, list) and len(data) > 0:
                for entry in data:
                    print(f"Username: {entry.get('username', 'Unknown')}")
                    print(f"Exposure count: {entry.get('count', 0)}\n")
                    exposures = entry.get('exposures', [])

                    if exposures:
                        print("Exposure Details:")
                        for exposure in exposures:
                            if isinstance(exposure, dict):
                                # Exposure with full details
                                print(f"  ID: {exposure.get('id', 'N/A')}")
                                print(f"  Title: {exposure.get('title', 'N/A')}")
                                print(f"  Entries: {exposure.get('entries', 'N/A')}")
                                print(f"  Date: {exposure.get('date', 'N/A')}")
                                print(f"  Category: {exposure.get('category', 'N/A')}")
                                print(f"  Source: {exposure.get('source', 'N/A')}")
                                print(f"  Password Type: {exposure.get('passwordType', 'N/A')}")
                                print(f"  Exposed Data: {', '.join(exposure.get('exposedData', []))}")
                                print(f"  Date Added: {exposure.get('dateAdded', 'N/A')}")
                                print(f"  Domains Affected: {exposure.get('domainsAffected', 'N/A')}")
                                print(f"  Source URLs: {exposure.get('sourceURLs', [])}")
                            else:
                                # Exposure is just an ID, not a dict with details
                                print(f"  Exposure ID: {exposure}")
                            print("-" * 40)
                    else:
                        print("No exposures found.")
            else:
                print("No breaches found for given username.")
        else:
            print(f"Failed to query Enzoic API: Status code {response.status_code}")
            print(f"Response: {response.text}")
    except Exception as e:
        print(f"Error checking breaches: {e}")

def check_breach_rapidapi(email, rapidapi_key):
    print(f"Checking breaches for {email} on RapidAPI Breach Directory")
    url = f"https://breachdirectory.p.rapidapi.com/?func=auto&term={quote(email)}"
    headers = {
        'x-rapidapi-key': rapidapi_key,
        'x-rapidapi-host': "breachdirectory.p.rapidapi.com"
    }
    response = requests.get(url, headers=headers)  # requests auto-follows redirects

    print(f"Status: {response.status_code} {response.reason}")
    print("Raw response:", response.text)
    try:
        result_obj = response.json()
        breaches = result_obj.get("result", [])
        if breaches:
            for breach in breaches:
                print(f"Source(s): {', '.join(breach.get('sources', ['Unknown']))}")
                print(f"Password Exposed: {breach.get('hash_password', False)}")
                print(f"SHA1: {breach.get('sha1', 'N/A')}")
                print(f"Example Password: {breach.get('password', 'N/A')}")
                print("-" * 40)
        else:
            print("No breaches found.")
    except Exception as e:
        print("Failed to parse or display API response:", e)
        print("Raw response:", response.text)