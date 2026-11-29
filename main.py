import argparse
import json
import sys
from datetime import datetime, timezone


def main(argv=None):
    parser = argparse.ArgumentParser(description="OSINT Toolkit CLI")
    parser.add_argument("--target", required=True, help="Domain, IP, email, username or filename")
    parser.add_argument(
        "--modules", nargs="+", required=True,
        choices=["social", "domain", "metadata", "breach", "reputation"],
    )
    parser.add_argument("--json", action="store_true", help="Emit one JSON array")
    args = parser.parse_args(argv)

    from dotenv import load_dotenv
    from utils import LookupError

    load_dotenv(override=False)
    results = []
    for module in dict.fromkeys(args.modules):
        data = {}
        errors = []
        try:
            if module == "social":
                from social import scrape_instagram
                data, errors = scrape_instagram(args.target)
            elif module == "domain":
                from domain import enumerate_domain
                data, errors = enumerate_domain(args.target)
            elif module == "metadata":
                from metadata import extract_metadata
                data = extract_metadata(args.target)
            elif module == "breach":
                from breach import check_breach
                data = check_breach(args.target)
            else:
                from reputation import check_reputation
                data = check_reputation(args.target)
        except LookupError as exc:
            errors.append(str(exc))

        status = "ok"
        if errors:
            status = "partial" if data else "error"
        elif (not any(data.values())
              or (module == "breach" and data["exposure_count"] == 0)):
            status = "empty"
        results.append({
            "module": module,
            "source": {
                "social": "Instagram", "domain": "Amass / WHOIS / DNS",
                "metadata": "ExifTool", "breach": "Enzoic", "reputation": "VirusTotal",
            }[module],
            "checked_at": datetime.now(timezone.utc).isoformat(),
            "status": status,
            "data": data,
            "errors": errors,
        })

    if args.json:
        print(json.dumps(results, default=str))
    else:
        for result in results:
            print(f"{result['module']} ({result['source']}): {result['status']}")
            if result["data"]:
                print(json.dumps(result["data"], indent=2, default=str))
            for error in result["errors"]:
                print(f"{result['module']}: {error}", file=sys.stderr)
    return int(any(result["errors"] for result in results))


if __name__ == "__main__":
    raise SystemExit(main())
