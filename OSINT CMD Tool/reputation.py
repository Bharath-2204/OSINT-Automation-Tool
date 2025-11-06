import os
import requests

def check_reputation(domain):
    api_key = os.getenv('VT_API_KEY')
    if not api_key:
        print("VT_API_KEY environment variable is not set.")
        return

    url = "https://www.virustotal.com/vtapi/v2/domain/report"
    params = {"apikey": api_key, "domain": domain}

    resp = requests.get(url, params=params)
    if resp.status_code == 200:
        data = resp.json()
        categories = data.get('categories', {})
        detected_urls = data.get('detected_urls', [])
        subdomains = data.get('subdomains', [])
        resolutions = data.get('resolutions', [])
        whois = data.get('whois', '')

        print(f"Categories: {categories}")
        print(f"Subdomains: {subdomains}")

        print("\nPassive DNS Resolutions:")
        for res in resolutions:
            print(f"  {res.get('ip_address')} (last resolved: {res.get('last_resolved')})")

        print("\nDetected URLs:")
        for url_entry in detected_urls:
            print(f"  {url_entry['url']}: {url_entry['positives']}/{url_entry['total']} (last scan: {url_entry['scan_date']})")

        print("\nDownloaded/Referrer Samples:")
        for sample in data.get('detected_downloaded_samples', []):
            print(f"  Detected sample: {sample['sha256']} ({sample['positives']}/{sample['total']}, {sample['date']})")
        for sample in data.get('undetected_downloaded_samples', []):
            print(f"  Undetected sample: {sample['sha256']} ({sample['positives']}/{sample['total']}, {sample['date']})")
        for sample in data.get('undetected_referrer_samples', []):
            print(f"  Referrer (undetected): {sample['sha256']} ({sample['positives']}/{sample['total']}, {sample['date']})")

        print("\nWHOIS:\n" + (whois.strip() if whois else "No WHOIS available."))

    else:
        print(f"Failed to retrieve data: {resp.status_code}")
