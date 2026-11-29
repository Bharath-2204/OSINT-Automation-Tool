import hashlib
import os
import re

from utils import LookupError, get_json


def check_breach(email):
    email = email.strip().lower()
    if not re.fullmatch(r"[^@\s]+@[^@\s]+\.[^@\s]+", email):
        raise LookupError("Expected an email address.")
    key = os.getenv("ENZOIC_API_KEY")
    secret = os.getenv("ENZOIC_API_SECRET")
    if not key or not secret:
        raise LookupError("Set ENZOIC_API_KEY and ENZOIC_API_SECRET to use Enzoic.")
    digest = hashlib.sha256(email.encode()).hexdigest()
    payload = get_json(
        "Enzoic",
        "https://api.enzoic.com/v1/exposures-for-usernames",
        params={"usernames": digest, "includeExposureDetails": 1},
        auth=(key, secret),
        allow_redirects=False,
    )
    if not isinstance(payload, list) or len(payload) != 1:
        raise LookupError("Enzoic returned an unexpected response.")
    try:
        entry = payload[0]
        exposures = entry["exposures"]
        if not isinstance(exposures, list):
            raise TypeError
        count = entry.get("count", len(exposures))
        if type(count) is not int or count < len(exposures):
            raise TypeError
        details = [
            {field: exposure.get(field) for field in ("title", "date", "category", "exposedData")}
            for exposure in exposures
            if isinstance(exposure, dict)
        ]
    except (AttributeError, KeyError, TypeError):
        raise LookupError("Enzoic returned unexpected exposure data.") from None
    return {
        "date_filter": None,
        "exposure_count": count,
        "exposures": details,
    }
