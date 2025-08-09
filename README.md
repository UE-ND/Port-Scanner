# Basic Port Scanner

A simple Python TCP port scanner that checks common ports on a target system.

## Features
- Scans pre-defined common ports (Top 20 TCP ports)
- Supports custom port ranges (e.g., `1-100`)
- Supports individual port specification (e.g., `80,443`)
- Provides timestamped scan reports
- Includes socket timeout handling

## Usage
```bash
python3 port_scanner.py <target_ip> [-p <port_spec>]

# Scan using common ports
python3 port_scanner.py 192.168.1.1

# Scan custom port range
python3 port_scanner.py 192.168.1.1 -p 1-100

# Scan specific ports
python3 port_scanner.py 192.168.1.1 -p 22,80,443