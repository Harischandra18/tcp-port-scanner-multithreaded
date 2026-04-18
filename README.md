# 🔍 TCP Port Scanner

> A fast, multi-threaded TCP port scanner with banner grabbing and a clean CLI interface — built for network reconnaissance and security auditing.

---

## 📌 Description

**TCP Port Scanner** is a Python-based security tool that scans a target host for open TCP ports using concurrent threads, identifies running services, and attempts to grab service banners for fingerprinting. Built entirely on Python's standard library, it requires zero external dependencies.

This tool is designed to be accurate, fast, and easy to use — suitable for penetration testers, sysadmins, and security researchers performing authorized network assessments.

---

## ✨ Features

- **TCP Connect Scanning** — Uses full TCP handshake for reliable open port detection
- **Multi-threaded Engine** — Configurable thread pool (`ThreadPoolExecutor`) for high-speed scanning
- **Banner Grabbing** — Fetches service banners from open ports to identify software/versions
- **Service Fingerprinting** — Maps 60+ well-known ports to service names
- **Clean CLI Interface** — `argparse`-powered with helpful flags and usage examples
- **File Output** — Optionally export results to a structured `.txt` report
- **Robust Error Handling** — Gracefully handles unreachable hosts, timeouts, and invalid inputs
- **Zero Dependencies** — Uses Python standard library only (`socket`, `concurrent.futures`, `argparse`)

---

## 🛠 Tech Stack

| Component      | Technology                              |
|----------------|-----------------------------------------|
| Language       | Python 3.8+                             |
| Concurrency    | `concurrent.futures.ThreadPoolExecutor` |
| Networking     | `socket` (TCP Connect)                  |
| CLI            | `argparse`                              |
| Data Modeling  | `dataclasses`                           |

---

## 📦 Installation

### Prerequisites
- Python 3.8 or higher

### Steps

```bash
# 1. Clone the repository
git clone https://github.com/yourusername/tcp-port-scanner.git
cd tcp-port-scanner

# 2. (Optional) Create a virtual environment
python3 -m venv venv
source venv/bin/activate    # Linux/macOS
venv\Scripts\activate       # Windows

# 3. No dependencies to install — standard library only
#    But you can verify:
python3 -c "import socket, concurrent.futures, argparse; print('All good!')"

# 4. Make the script executable (Linux/macOS)
chmod +x main.py
```

---

## 🚀 Usage

### Basic Syntax

```bash
python3 main.py --target <IP_OR_DOMAIN> [OPTIONS]
```

### Available Arguments

| Flag             | Type    | Default | Description                          |
|------------------|---------|---------|--------------------------------------|
| `--target`       | string  | —       | Target IP address or domain (required)|
| `--start-port`   | int     | 1       | First port in scan range             |
| `--end-port`     | int     | 1024    | Last port in scan range              |
| `--threads`      | int     | 100     | Number of concurrent threads         |
| `--timeout`      | float   | 1.0     | Socket timeout per port (seconds)    |
| `--output`       | string  | None    | Save results to a file               |
| `--no-banner`    | flag    | False   | Disable banner grabbing (faster)     |

### Example Commands

```bash
# Scan top 1024 ports on a domain
python3 main.py --target scanme.nmap.org --start-port 1 --end-port 1024

# Full port scan with aggressive threading
python3 main.py --target 192.168.1.1 --start-port 1 --end-port 65535 --threads 500 --timeout 0.5

# Fast scan without banner grabbing
python3 main.py --target 10.0.0.1 --start-port 1 --end-port 1024 --no-banner

# Scan specific range and save to file
python3 main.py --target example.com --start-port 20 --end-port 443 --output results.txt

# Slow and thorough scan (low threads, high timeout)
python3 main.py --target 172.16.0.5 --start-port 1 --end-port 65535 --threads 50 --timeout 3.0
```

---

## 📊 Sample Output

```
============================================================
  TCP Port Scanner
============================================================
  Target   : scanme.nmap.org (45.33.32.156)
  Ports    : 1 - 1024
  Threads  : 100
  Timeout  : 1.0s
  Banners  : Yes
============================================================

  Scanning 1024 ports...

  [+] Port 22     OPEN   SSH
  [+] Port 80     OPEN   HTTP
  [+] Port 443    OPEN   HTTPS
  Progress: 1024/1024 ports scanned (312 ports/sec)
  Completed in 3.28s

  PORT     STATUS     SERVICE              BANNER
  -------- ---------- -------------------- ----------------------------------------
  22       OPEN       SSH                  SSH-2.0-OpenSSH_6.6.1p1 Ubuntu-2ubuntu2.13
  80       OPEN       HTTP                 HTTP/1.0 404 Not Found | Content-Type: tex...
  443      OPEN       HTTPS                -

  Scan complete. 3 open port(s) found.
```

### File Output (`results.txt`)

```
TCP Port Scan Report
============================================================
Target     : scanme.nmap.org (45.33.32.156)
Port Range : 1 - 1024
Timestamp  : 2025-09-01 14:32:05
Open Ports : 3
============================================================

PORT     STATUS     SERVICE              BANNER
-------- ---------- -------------------- ----------------------------------------
22       OPEN       SSH                  SSH-2.0-OpenSSH_6.6.1p1 Ubuntu-2ubuntu2.13
80       OPEN       HTTP                 HTTP/1.0 404 Not Found | Content-Type: tex...
443      OPEN       HTTPS                -
```

---

## 🗂 Project Structure

```
port_scanner/
│
├── main.py                  # Entry point: CLI parsing and scan orchestration
│
├── scanner/
│   ├── __init__.py          # Package initializer
│   ├── scanner.py           # PortScanner class with ThreadPoolExecutor engine
│   ├── banner.py            # Banner grabbing with protocol-aware probing
│   └── utils.py             # Host resolution, validation, formatting, file output
│
├── requirements.txt         # No external dependencies
└── README.md                # Project documentation
```

---

## 🔮 Future Improvements

- **UDP Scanning** — Add UDP port scanning mode alongside TCP
- **OS Fingerprinting** — Estimate target OS via TTL and TCP window size
- **CVE Lookup** — Cross-reference detected service versions against CVE databases
- **JSON/CSV Output** — Structured export formats for pipeline integration
- **Async Engine** — Replace `ThreadPoolExecutor` with `asyncio` for higher throughput
- **Rate Limiting / Evasion** — Add scan throttling and randomized port order to avoid IDS detection
- **GUI Dashboard** — Terminal UI using `rich` or `curses` for live scan visualization
- **CI/CD Pipeline** — Add GitHub Actions with `pytest` unit tests for core modules

---

## ⚠️ Disclaimer

> **This tool is intended for authorized security testing and educational purposes only.**
>
> Scanning systems or networks without explicit written permission from the owner is **illegal** and may violate the Computer Fraud and Abuse Act (CFAA), the UK Computer Misuse Act, or equivalent laws in your jurisdiction.
>
> The author assumes **no liability** for any misuse or damage caused by this tool. Always obtain proper authorization before conducting any network scanning or penetration testing activity.
>
> Use responsibly. Hack ethically.

---

## 📄 License

MIT License — see `LICENSE` for details.
