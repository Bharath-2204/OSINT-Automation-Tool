import subprocess

import dns.resolver
import whois

from utils import domain_name


def enumerate_domain(target):
    name = domain_name(target)
    data = {}
    errors = []
    try:
        result = subprocess.run(
            ["amass", "enum", "-d", name], capture_output=True, text=True, timeout=60
        )
        if result.returncode:
            errors.append(f"Amass failed with exit code {result.returncode}.")
        else:
            data["amass_output"] = result.stdout.splitlines()
    except FileNotFoundError:
        errors.append("Install Amass and add it to PATH.")
    except subprocess.TimeoutExpired:
        errors.append("Amass timed out.")
    except (OSError, UnicodeError):
        errors.append("Could not read Amass output.")

    try:
        data["whois"] = dict(whois.whois(name, timeout=10, quiet=True, ignore_socket_errors=False))
    except Exception:
        errors.append("WHOIS lookup failed.")

    try:
        answers = dns.resolver.resolve(name, "A", lifetime=10)
        data["a_records"] = [record.to_text() for record in answers]
    except (dns.resolver.NXDOMAIN, dns.resolver.NoAnswer):
        data["a_records"] = []
    except dns.exception.DNSException:
        errors.append("DNS lookup failed.")
    return data, errors
