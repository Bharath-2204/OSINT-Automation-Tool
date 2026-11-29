import ipaddress
import os

from utils import LookupError, domain_name, get_json


def check_reputation(target):
    key = os.getenv("VT_API_KEY")
    if not key:
        raise LookupError("Set VT_API_KEY to use VirusTotal.")
    try:
        address = ipaddress.ip_address(target)
    except ValueError:
        resource = "domains"
        value = domain_name(target)
    else:
        if "%" in target:
            raise LookupError("Use an IP address without a zone identifier.")
        resource = "ip_addresses"
        value = str(address)
    payload = get_json(
        "VirusTotal",
        f"https://www.virustotal.com/api/v3/{resource}/{value}",
        headers={"x-apikey": key},
        allow_redirects=False,
    )
    try:
        attributes = payload["data"]["attributes"]
        stats = attributes["last_analysis_stats"]
        if not isinstance(stats, dict):
            raise TypeError
        return {
            "indicator": value,
            "analysis_stats": stats,
            "categories": attributes.get("categories"),
            "last_analysis_date": attributes.get("last_analysis_date"),
            "reputation": attributes.get("reputation"),
        }
    except (KeyError, TypeError, AttributeError):
        raise LookupError("VirusTotal returned an unexpected report.") from None
