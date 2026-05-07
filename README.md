# 🛡️ Log Security Analyzer

<div align="center">

![Python](https://img.shields.io/badge/Python-3.7%2B-3776AB?style=for-the-badge&logo=python&logoColor=white)
![Platform](https://img.shields.io/badge/Platform-Linux%20%7C%20Windows%20%7C%20macOS-lightgrey?style=for-the-badge)
![License](https://img.shields.io/badge/License-MIT-22c55e?style=for-the-badge)
![Dependencies](https://img.shields.io/badge/Dependencies-None-orange?style=for-the-badge)
![Status](https://img.shields.io/badge/Status-Active-brightgreen?style=for-the-badge)

**A modular Python CLI tool for parsing security logs, detecting brute-force login attempts, and flagging unauthorized access — with automatic risk-tiered reporting.**

[Features](#-features) · [Quick Start](#-quick-start) · [How It Works](#-how-it-works) · [Report Format](#-report-format) · [Project Structure](#-project-structure) · [Roadmap](#-roadmap)

</div>

---

## 📖 Overview

**Log Security Analyzer** is a lightweight, dependency-free Python tool that processes raw server/auth log files and produces structured security reports. It uses a modular detector architecture — each threat type lives in its own detector module — making it easy to extend with new detection rules without touching core logic.

Out of the box it detects:

- **Brute-force / credential stuffing** — failed login attempts grouped by IP with automatic LOW / MEDIUM / HIGH risk tiers
- **Unauthorized access** — HTTP 401/403 or equivalent access-denied events per IP, flagged as CRITICAL

Reports are written both to the terminal (with severity labels) and to a timestamped `.txt` file in the `reports/` directory.

---

## ✨ Features

| Feature | Details |
|---|---|
| 🔍 **Failed Login Detection** | Counts failed login attempts per IP; classifies as LOW / MEDIUM / HIGH risk |
| 🚫 **Unauthorized Access Detection** | Flags IPs triggering access-denied / 401 / 403 responses as CRITICAL |
| 📊 **Risk Tiering** | Automatic severity scoring: < 3 attempts = LOW, 3–4 = MEDIUM, 5+ = HIGH |
| 📝 **Dual Output** | Results printed to stdout AND saved to `reports/security_report.txt` |
| 🕒 **Timestamped Reports** | Every report includes a `Generated on <datetime>` header |
| 🧩 **Modular Detectors** | Each threat type is an isolated Python module — add new detectors in minutes |
| 📦 **Zero Dependencies** | Built entirely on the Python standard library — no `pip install` required |
| 🖥️ **Cross-Platform** | Runs on Linux, Windows, and macOS |

---

## 🚀 Quick Start

### Prerequisites

- Python **3.7** or higher
- No external packages needed

### Installation

```bash
# Clone the repository
git clone https://github.com/godkira8600/Log-Security-Analyzer.git

# Move into the project directory
cd Log-Security-Analyzer
```

### Run

```bash
python main.py
```

The tool will:
1. Read `logs/sample_logs-bf.txt`
2. Print a severity-labeled security report to the terminal
3. Write a full report to `reports/security_report.txt`

---

## 🧠 How It Works

### Architecture

```
main.py
├── reads  →  logs/sample_logs-bf.txt
├── calls  →  detectors/failed_login_detector.py
├── calls  →  detectors/unauthorized_access_detector.py
└── writes →  reports/security_report.txt
```

`main.py` is the orchestrator. It reads the log file, delegates detection to each detector module, then aggregates results for both terminal and file output.

### Risk Scoring Logic

Every IP observed in the logs is evaluated against this tiering matrix:

```
Failed Login Attempts per IP
┌─────────────────┬──────────────┬──────────────────────┐
│  Attempt Count  │  Risk Level  │  Label               │
├─────────────────┼──────────────┼──────────────────────┤
│     1 – 2       │  LOW         │  [LOW RISK]          │
│     3 – 4       │  MEDIUM      │  [MEDIUM RISK]       │
│     5 +         │  HIGH        │  [HIGH RISK]         │
└─────────────────┴──────────────┴──────────────────────┘

Unauthorized / Access-Denied Events per IP
┌─────────────────┬──────────────┬──────────────────────┐
│  Any count      │  CRITICAL    │  [CRITICAL]          │
└─────────────────┴──────────────┴──────────────────────┘
```

### Detector Modules

| Module | File | Detects |
|---|---|---|
| `failed_login` | `detectors/failed_login_detector.py` | Repeated authentication failures per source IP |
| `unauthorized_access` | `detectors/unauthorized_access_detector.py` | Access-denied / 401 / 403 events per source IP |

Each detector receives the full list of log lines and returns a dictionary of `{ ip_address: count }`.

---

## 📋 Report Format

### Terminal Output

```
------------Security Report------------

---------Failed Login Attempts---------

[LOW RISK]    IP 192.168.1.10 --> 2
[MEDIUM RISK] IP 10.0.0.5    --> 4
[HIGH RISK]   IP 203.0.113.9 --> 7

Total Number Of Attempts : 13

-----------Unauthorized Access Attempts------------

[CRITICAL] Unauthorized Access From 198.51.100.22 --> 3

Total Unauthorized Access Attempts : 3

---------------------------------------
```

### File Report (`reports/security_report.txt`)

```
---------Security Report---------

Generated on 2026-05-07 14:32:11.045812

Total Analyzed logs : 240
Total Failed Login Attempts : 13
Total Unauthorized Access Attempts : 3

-----------Failed Login---------

[LOW RISK]    IP 192.168.1.10 --> 2
[MEDIUM RISK] IP 10.0.0.5    --> 4
[HIGH RISK]   IP 203.0.113.9 --> 7

-----------Unauthorized Access------------

[CRITICAL] Unauthorized Access From 198.51.100.22 --> 3

---------------------------------------
```

---

## 📁 Project Structure

```
Log-Security-Analyzer/
│
├── main.py                               # Entry point — orchestrates detection & reporting
│
├── detectors/
│   ├── failed_login_detector.py          # Parses & counts failed login attempts per IP
│   └── unauthorized_access_detector.py   # Detects unauthorized / access-denied events per IP
│
├── logs/
│   └── sample_logs-bf.txt               # Sample log file for testing
│
├── reports/
│   └── security_report.txt              # Auto-generated on each run
│
├── requirements.txt                      # Empty — no external dependencies
├── .gitignore
└── README.md
```

---

## 🔧 Using Your Own Log Files

By default, the tool reads `logs/sample_logs-bf.txt`. To analyze your own log file, update this line in `main.py`:

```python
# Before
with open('logs/sample_logs-bf.txt', 'r', encoding='utf-8') as z:

# After — point to your own log file
with open('logs/your_auth.log', 'r', encoding='utf-8') as z:
```

The detectors parse standard authentication log formats. For best results, use logs structured similarly to Linux `auth.log` or Apache/Nginx access logs.

---

## ➕ Adding a New Detector

The modular architecture makes extending the tool straightforward.

**Step 1 — Create your detector in `detectors/`:**

```python
# detectors/port_scan_detector.py

def port_scan(logs):
    """
    Detects port scan patterns from log lines.
    Returns: dict { ip_address: scan_count }
    """
    ip_counts = {}
    for line in logs:
        if "SYN" in line or "port scan" in line.lower():
            ip = line.split()[0]  # adjust to match your log format
            ip_counts[ip] = ip_counts.get(ip, 0) + 1
    return ip_counts
```

**Step 2 — Import and call it in `main.py`:**

```python
from detectors import port_scan_detector as port_scan

ip_scans = port_scan.port_scan(logs)

print("\n-----------Port Scan Attempts------------\n")
for ip, count in ip_scans.items():
    print(f"[WARNING] Port Scan From {ip} --> {count} probes")
```

No changes needed to any other file.

---

## ⚠️ Limitations

- **Log format dependency** — detectors are tuned to the sample log format included in the repo; custom log formats may require parsing adjustments inside each detector.
- **Static log file path** — the input file is hardcoded in `main.py`; there is no CLI argument support yet.
- **No real-time monitoring** — the tool performs a single-pass analysis and does not watch files for live events.
- **Report overwriting** — each run overwrites `reports/security_report.txt` rather than appending a new timestamped file.

---

## 🔮 Roadmap

- [ ] CLI argument support (`--log`, `--output`, `--threshold`)
- [ ] Real-time log tailing / live monitoring mode
- [ ] JSON and CSV export formats
- [ ] IP geolocation enrichment
- [ ] Additional detectors: port scanning, SQL injection patterns, SSH brute-force
- [ ] Configurable risk thresholds via a YAML/JSON config file
- [ ] HTML report generation with summary charts
- [ ] Append mode for reports (timestamped file per run)

---

## 🤝 Contributing

Contributions are welcome! Suggested workflow:

1. **Fork** the repository
2. **Create** a feature branch: `git checkout -b feature/new-detector`
3. **Write** your detector in `detectors/` following the existing module pattern
4. **Test** it against the provided sample logs
5. **Commit**: `git commit -m "Add: <detector name> detector"`
6. **Push**: `git push origin feature/new-detector`
7. **Open** a Pull Request describing what the detector catches and how it works

Please keep each PR focused on a single feature or fix.

---

## 📄 License

This project is open source and available under the [MIT License](LICENSE).

---

## 👤 Author

**godkira8600**

- GitHub: [@godkira8600](https://github.com/godkira8600)

---

> **Disclaimer:** This tool is intended for **educational and defensive security** purposes only. Only analyze logs from systems you own or have explicit authorization to inspect. The author assumes no responsibility for misuse.
