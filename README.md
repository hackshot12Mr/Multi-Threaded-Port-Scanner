# 🔍 Python Multi-Threaded Port Scanner

A fast, lightweight, and multi-threaded TCP Port Scanner built with Python. It scans target hosts for open ports, identifies running services, performs **Banner Grabbing**, and exports clean scan reports to **JSON** or **TXT** formats.

## ✨ Features

- **Fast Multi-Threaded Scanning:** Uses `ThreadPoolExecutor` (100 concurrent threads) to scan ports 1–1024 in seconds.
- **Banner Grabbing:** Retrieves service banners (e.g., OpenSSH, Apache versions) including HTTP `HEAD` requests for web ports (`80`, `8080`).
- **Service Identification:** Automatically maps open ports to their standard service names.
- **Report Exporting:** Saves sorted scan results with timestamps in either `.json` or `.txt` format.
- **Zero External Dependencies:** Built entirely using Python's standard library (`socket`, `threading`, `concurrent.futures`, `json`, `datetime`).

## 🛠️ Requirements

- Python 3.7 or higher

## 🚀 Installation & Usage

1. Clone the repository:
   ```bash
   git clone https://github.com/hackshot12Mr/Multi-Threaded-Port-Scanner.git
   cd Multi-Threaded-Port-Scanner
   python port_scanner.py
