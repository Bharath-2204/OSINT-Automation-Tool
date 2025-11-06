# 🕵️‍♂️ OSINT Command Line Automation Tool

The **OSINT Command Line Automation Tool** is a modular and extensible Python framework designed to streamline open source intelligence investigations. It automates a wide range of reconnaissance and threat intelligence tasks, including domain and IP reputation checks, passive DNS lookups, WHOIS information retrieval, breach data analysis, subdomain enumeration, and social media profile scraping. The tool also incorporates forensic metadata extraction from image files via ExifTool, enabling comprehensive digital evidence collection. By aggregating diverse intelligence sources into a unified CLI tool, it empowers cybersecurity analysts and investigators with efficient data gathering and correlation capabilities.

---

##  Features

- 🔍 **Automated domain and IP reputation analysis** (VirusTotal v2 API)  
- 📱 **Instagram account analyzer** — collect public profile intelligence such as username, bio, followers and following count  
- 🌐 **Passive DNS**, **URL**, **subdomain**, and **WHOIS extraction**
- 🛡️ **Email breach detection** — check if an email appears in known data breaches using breach databases or APIs 
- 🧾 **Forensic metadata extraction** from images via ExifTool  
- 🧩 **Modular CLI design** for easy scripting and integration  

---

## 🧰 Installation

### 1. Clone the Repository
```bash
git clone https://github.com/yourusername/osint-cli-tool.git
cd osint-cli-tool ```
```

### 2. Set up a virtual environment(optional)
```bash
python -m venv venv
source venv/bin/activate       # On Windows: venv\Scripts\activate
```

### 3. Install dependencies
```bash
pip install -r requirements.txt
```

### 4. Configure API Keys
Create a .env file in the project root and add your VirusTotal API key:
```bash
VIRUSTOTAL_API_KEY=your_api_key_here
```

---

## 💻 Usage

Basic command-line usage examples:
```bash
python osint_cli.py --domain example.com
python osint_cli.py --reputation 8.8.8.8
python osint_cli.py --image suspicious.jpg
```

---

## ⚙️ Command-Line Options

| Option       | Description                                 |
|---------------|---------------------------------------------|
| `--domain`    | Analyze domain reputation and intelligence  |
| `--social`    | Analyze Instagram account of a user         |
| `--image`     | Extract forensic metadata                   |
| `--reputation`| Analyze IP reputation                       |
| `--breach`    | Check if email is present in any breach     |



