# StudyShield LAN

A Python-based LAN monitoring project that helps identify devices connected to a local network.

StudyShield is designed as a learning project to explore Python, network discovery, command-line interfaces, and Linux networking.

## Features

- **Network Discovery:** Discover devices visible on the local network.
- **IP Address Detection:** Identify discovered devices by their IP addresses.
- **MAC Address Detection:** Display MAC addresses associated with discovered devices.
- **Gateway Detection:** Automatically identify the default network gateway.
- **Interface Detection:** Identify the active network interface.
- **Python CLI:** Interact with the application through terminal commands.

## Project Structure

```text
studyshield-lan/
├── main.py
├── scan.py
├── network.py
├── countdown.py
├── README.md
├── requirements.txt
├── .gitignore
└── LICENSE
```

## Requirements

- Linux operating system
- Python 3.10+
- Scapy
- Git

## Installation

Clone the repository:

```bash
git clone https://github.com/Ashutosh792007/StudyShield-lan.git
cd StudyShield-lan
```

Create a virtual environment:

```bash
python3 -m venv .venv
source .venv/bin/activate
```

Install dependencies:

```bash
pip install scapy
```

## Network Discovery

Run the network discovery functionality:

```bash
sudo .venv/bin/python main.py scan
```

The scanner displays discovered devices and their associated network information.

## How It Works

StudyShield is organized into separate Python modules:

| File | Responsibility |
|---|---|
| `main.py` | Application entry point and CLI handling |
| `scan.py` | Local network device discovery |
| `network.py` | Gateway and interface detection |
| `countdown.py` | Countdown and timing utilities |

## Learning Objectives

This project explores:

- Python modules and packages
- Object-oriented programming
- Command-line argument handling
- Network interfaces and gateways
- IP and MAC addressing
- Network discovery with Scapy
- Multithreading and event handling

## Platform

Developed and tested on Linux.

## Responsible Use

Use network discovery features only on networks you own or have permission to monitor. Respect network privacy and applicable laws.

## Author

**Ashutosh Kumar Pandey**

GitHub: [@Ashutosh792007](https://github.com/Ashutosh792007)

---

If you find this project interesting, feel free to explore the code and share constructive feedback.
