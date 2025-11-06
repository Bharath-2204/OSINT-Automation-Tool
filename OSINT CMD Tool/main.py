import argparse
from social import scrape_instagram
from domain import enumerate_domain
from metadata import extract_metadata
from breach import check_breach
from breach import check_breach_rapidapi
from reputation import check_reputation
import os

def main():
    parser = argparse.ArgumentParser(description='OSINT Toolkit CLI')
    parser.add_argument('--target', required=True, help='Target domain, username, IP or filename')
    parser.add_argument('--modules', nargs='+', choices=['social', 'domain', 'metadata', 'breach', 'reputation'], required=True, help='Modules to run')
    args = parser.parse_args()
    api_key = os.getenv("ENZOIC_API_KEY")
    api_secret = os.getenv("ENZOIC_API_SECRET")
    rapid_api_key = os.getenv("RAPID_API_KEY")
    if 'social' in args.modules:
        scrape_instagram(args.target)
    if 'domain' in args.modules:
        enumerate_domain(args.target)
    if 'metadata' in args.modules:
        extract_metadata(args.target)
    if 'breach' in args.modules:
        check_breach(args.target, api_key, api_secret)
        # check_breach_rapidapi(args.target, rapid_api_key)
    if 'reputation' in args.modules:
        check_reputation(args.target)

if __name__ == '__main__':
    main()
