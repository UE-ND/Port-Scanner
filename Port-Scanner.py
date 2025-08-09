"""
Basic Port Scanner
Author:UE-ND
Date: August 9 2025
"""

import socket
import argparse
from datetime import datetime

# Define common ports (Top 20 TCP ports)
COMMON_PORTS = [
    21,    # FTP
    22,    # SSH
    23,    # Telnet
    25,    # SMTP
    53,    # DNS
    80,    # HTTP
    110,   # POP3
    111,   # RPC
    135,   # MSRPC
    139,   # NetBIOS
    143,   # IMAP
    443,   # HTTPS
    445,   # SMB
    993,   # IMAPS
    995,   # POP3S
    1723,  # PPTP
    3306,  # MySQL
    3389,  # RDP
    5900,  # VNC
    8080   # HTTP Proxy
]

def scan_port(target, port):
    """Attempt TCP connection to specified port on target host"""
    try:
        # Create socket object with TCP configuration
        sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        # Set timeout to 1 second to prevent hanging
        sock.settimeout(1)
        # Attempt connection to target on specified port
        result = sock.connect_ex((target, port))
        # Check connection result (0 = success)
        if result == 0:
            return True
        return False
    except Exception as e:
        # Handle socket errors silently
        return False
    finally:
        # Ensure socket closure after scan
        sock.close()

def parse_arguments():
    """Parse command-line arguments"""
    parser = argparse.ArgumentParser(
        description="Basic TCP Port Scanner",
        epilog="WARNING: Only scan networks you have explicit permission to access!"
    )
    parser.add_argument(
        "target", 
        help="Target IP address to scan"
    )
    parser.add_argument(
        "-p", "--ports", 
        help="Port range (e.g., 1-100) or list (e.g., 80,443). Default: common ports",
        default=None
    )
    return parser.parse_args()

def parse_ports(port_arg):
    """Convert port string to sorted list of integers"""
    ports = []
    if not port_arg:
        return COMMON_PORTS
    
    # Handle comma-separated ports
    if ',' in port_arg:
        for item in port_arg.split(','):
            if '-' in item:
                start, end = map(int, item.split('-'))
                ports.extend(range(start, end + 1))
            else:
                ports.append(int(item))
    # Handle port range
    elif '-' in port_arg:
        start, end = map(int, port_arg.split('-'))
        ports = list(range(start, end + 1))
    # Handle single port
    else:
        ports = [int(port_arg)]
    
    # Remove duplicates and sort
    return sorted(set(ports))

def main():
    """Main execution function"""
    args = parse_arguments()
    target = args.target
    ports = parse_ports(args.ports)
    
    print(f"Scanning target: {target}")
    print(f"Ports to scan: {len(ports)}")
    print(f"Scan started: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
    print("-" * 50)
    
    open_ports = []
    for port in ports:
        status = scan_port(target, port)
        if status:
            print(f"Port {port}: OPEN")
            open_ports.append(port)
        else:
            print(f"Port {port}: CLOSED")
    
    print("-" * 50)
    print(f"Scan completed: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
    print(f"Open ports: {open_ports}")

if __name__ == "__main__":
    main()