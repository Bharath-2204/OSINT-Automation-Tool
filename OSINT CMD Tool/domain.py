import subprocess
import whois
import dns.resolver

def enumerate_domain(domain):
    print(f"Enumerating subdomains of {domain} using Amass")
    try:
        # Run Amass with JSON output for easier parsing, or just plain text
        result = subprocess.run(
            ['amass', 'enum', '-d', domain, '-o', '/dev/stdout'],
            capture_output=True,
            text=True
        )
        if result.returncode == 0:
            subdomains = result.stdout.splitlines()
            print(f"Subdomains found ({len(subdomains)}): {subdomains}")
        else:
            print(f"Amass failed with exit code {result.returncode}")
            print(f"Error output: {result.stderr}")
    except FileNotFoundError:
        print("Amass binary not found. Please install Amass and ensure it is in your PATH.")
    except Exception as e:
        print(f"Error running Amass: {e}")

    print(f"Fetching WHOIS info for {domain}")
    w = whois.whois(domain)
    print(w)

    print(f"Fetching DNS records for {domain}")
    try:
        answers = dns.resolver.resolve(domain, 'A')
        for rdata in answers:
            print(f"A record: {rdata.to_text()}")
    except Exception as e:
        print("Could not fetch DNS records:", e)
