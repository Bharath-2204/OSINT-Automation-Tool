# OSINT Command Line Automation Tool

A Python CLI for domain lookups, VirusTotal reputation reports, image metadata,
Enzoic breach exposure summaries, and public Instagram profile information.

## Setup

Use Python 3.12 or newer. For the GitHub repository, clone it first. For the
downloadable corrected copy, extract it and open the `OSINT CMD Tool` directory.

```bash
git clone https://github.com/Bharath-2204/OSINT-Automation-Tool.git
cd 'OSINT-Automation-Tool/OSINT CMD Tool'
python -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
python main.py --help
```

On Windows PowerShell, activate with `.venv\Scripts\Activate.ps1`. Install ExifTool
for `metadata` and Amass for subdomain enumeration in `domain`. Both executables
must be on PATH. Domain DNS and WHOIS can still run if Amass is unavailable.

Set credentials in your environment or in an `.env` file beside `main.py`.
Environment variables take precedence. Only the corresponding module needs each
credential.

```dotenv
VT_API_KEY=
ENZOIC_API_KEY=
ENZOIC_API_SECRET=
```

## Usage

```bash
python main.py --target example.com --modules reputation
python main.py --target 192.0.2.1 --modules reputation --json
python main.py --target ./photo.jpg --modules metadata
```

| Module | Input | Results |
| --- | --- | --- |
| `domain` | Domain | Amass output, WHOIS and DNS A records |
| `reputation` | Domain or IP | VirusTotal v3 analysis statistics |
| `metadata` | Local file | ExifTool output |
| `breach` | Email address | Enzoic exposure count and details across provider coverage, with no date filter |
| `social` | Instagram username | Public profile information |

Choose multiple modules in one invocation only when they accept the same target
type. The CLI sends lookup inputs to the corresponding providers. For Enzoic,
it sends a SHA-256 digest of the normalized email.

With `--json`, stdout contains an array of objects with `module`, `source`,
`checked_at` (UTC), `status`, `data`, and `errors`. Status is `ok`, `empty`,
`partial`, or `error`. The exit code is 0 for results without lookup errors,
1 for lookup failures or partial results, and 2 for command-line usage errors.

## Running tests

After installing the dependencies, run these commands from the repository root:

```bash
cd "OSINT CMD Tool"
python -m unittest discover -s ../tests -v
```

The six tests use mocked API responses and subprocesses, so they run without
API keys, network access, Amass, or ExifTool. They cover VirusTotal domain and
IP routing, breach output, metadata errors, partial domain results, and
request timeouts.
