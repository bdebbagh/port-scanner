from socket import *
from concurrent.futures import ThreadPoolExecutor
from functools import partial

def check_port(ip, port):
    s = socket(AF_INET, SOCK_STREAM)
    s.settimeout(1)

    result = s.connect_ex((ip, port))

    if result == 0:
        try:
            service = getservbyport(port)
        except OSError:
            service = "Unknown Service"

        print(f"\033[1;32m{service} of port number {port} is open\033[0m")
    s.close()

def scan_ports(ip, start_port=1, end_port=65536):
    port_checker = partial(check_port, ip)
    with ThreadPoolExecutor(max_workers=100) as executor:
        executor.map(port_checker, range(start_port, end_port))
