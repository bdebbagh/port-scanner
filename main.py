import argparse
import socket1
import scapy1
import sys

def main():
    parser = argparse.ArgumentParser(description='Port Scanner')
    parser.add_argument('ip', type=str, help='IP address to scan')
    parser.add_argument('--ports', type=str, default="1-65535",
                         help='Port range to scan, e.g. 1-1024')
    parser.add_argument('--syn', action='store_true',
                         help='Use SYN scan instead of TCP connect scan')
    args = parser.parse_args()

    start_port, end_port = args.ports.split('-')
    start_port = int(start_port)
    end_port = int(end_port) + 1  # +1 so the end port is inclusive

    if args.syn:
        scapy1.scan_ports_syn(args.ip, start_port, end_port)
    else:
        socket1.scan_ports(args.ip, start_port, end_port)

if __name__ == '__main__':
    try:
        # your scanner
            main()

    except KeyboardInterrupt:
        print("\n[!] Scan interrupted by user.")
        print("[*] Exiting...")
        sys.exit(0)
