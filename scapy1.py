from scapy.all import IP, TCP, sr1, send
from concurrent.futures import ThreadPoolExecutor
from functools import partial

def check_port_syn(ip, port):
    packet = IP(dst=ip) / TCP(dport=port, flags="S")
    response = sr1(packet, timeout=2, verbose=0)

    if response is None:
        print(f"\033[1;31m[?] {port}/tcp Filtered\033[0m")
        return

    if response.haslayer(TCP):
        flags = response[TCP].flags

        if flags == 0x12:
            print(f"\033[1;32m[+] {port}/tcp Open\033[0m")
            send(IP(dst=ip) / TCP(dport=port, flags="R"), verbose=0)
        elif flags == 0x14:
            pass  # closed — suppressed, same as before
        else:
            print(f"\033[1;33m[?] {port}/tcp TCP flags: {flags}\033[0m")
    else:
        print(f"\033[1;31m[?] {port}/tcp Unexpected response\033[0m")

def scan_ports_syn(ip, start_port=1, end_port=65536):
    port_checker = partial(check_port_syn, ip)
    with ThreadPoolExecutor(max_workers=100) as executor:
        executor.map(port_checker, range(start_port, end_port))
