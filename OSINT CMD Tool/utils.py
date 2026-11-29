import ipaddress
import re

import requests


class LookupError(Exception):
    """An error with a message safe to display to the CLI user."""


def get_json(provider, url, **kwargs):
    try:
        response = requests.get(url, timeout=(5, 15), **kwargs)
    except requests.Timeout:
        raise LookupError(f"{provider} request timed out.") from None
    except requests.RequestException:
        raise LookupError(f"{provider} request failed.") from None
    if response.status_code != 200:
        raise LookupError(f"{provider} returned HTTP {response.status_code}.")
    try:
        return response.json()
    except ValueError:
        raise LookupError(f"{provider} returned invalid JSON.") from None


def domain_name(target):
    try:
        ipaddress.ip_address(target)
    except ValueError:
        pass
    else:
        raise LookupError("Expected a domain name.")
    try:
        name = target.removesuffix(".").encode("idna").decode("ascii").lower()
    except UnicodeError:
        raise LookupError("Expected a valid domain name.") from None
    label = r"[a-z0-9](?:[a-z0-9-]{0,61}[a-z0-9])?"
    if len(name) > 253 or not re.fullmatch(rf"{label}(?:\.{label})+", name):
        raise LookupError("Expected a valid domain name.")
    return name
