# Port Scanner

A Python port scanner built in two modes:

- **Connect Scan** (`socket1.py`) — uses standard TCP sockets, lets the OS handle the full handshake
- **SYN Scan** (`scapy1.py`) — uses Scapy to manually craft raw SYN packets (stealth scan), requires root

Both modes are multi-threaded for speed and accessible through a single command-line interface (`main.py`).

## Project Structure

```
portscanner/
├── main.py         # CLI entry point (argparse)
├── socket1.py       # Connect scan (socket-based)
├── scapy1.py         # SYN scan (Scapy-based)
├── requirements.txt  # Python dependencies
├── Makefile          # Setup / run shortcuts
└── README.md
```

## Requirements

- Python 3.9+
- [Scapy](https://scapy.net/) (for SYN scan mode only)
- Root privileges (for SYN scan mode only — raw packet crafting)

## Setup

```bash
make setup
```

This creates a virtual environment (`env/`) and installs dependencies.

Or manually:

```bash
python3 -m venv env
source env/bin/activate
pip install scapy
```

## Usage

### Connect Scan (no root required)

```bash
python3 main.py <target_ip> --ports <start>-<end>
```

Example:
```bash
python3 main.py 127.0.0.1 --ports 1-1024
```

### SYN Scan (root required)

```bash
sudo ./env/bin/python main.py <target_ip> --ports <start>-<end> --syn
```

Example:
```bash
sudo ./env/bin/python main.py 192.168.1.1 --ports 1-1024 --syn
```

### Arguments

| Argument   | Description                                  | Default   |
|------------|-----------------------------------------------|-----------|
| `ip`       | Target IP address to scan                     | required  |
| `--ports`  | Port range in `start-end` format               | `1-65535` |
| `--syn`    | Use SYN scan instead of connect scan           | off       |

## How It Works

**Connect Scan:** for each port, a TCP socket attempts a full connection (`connect_ex`). The OS completes the 3-way handshake automatically. A return value of `0` means the port is open; anything else means closed or filtered (on timeout).

**SYN Scan:** for each port, a raw SYN packet is crafted and sent with Scapy. The response's TCP flags are inspected directly:
- `SYN-ACK` → port open (an RST is sent back to cleanly abandon the half-open connection)
- `RST-ACK` → port closed
- No response within timeout → port filtered

Both modes use `ThreadPoolExecutor` to check many ports concurrently instead of sequentially, since each check is I/O-bound (mostly spent waiting on network responses).

## Notes

- SYN scanning against `127.0.0.1` (loopback) is unreliable — raw packet capture behaves differently on loopback interfaces. Test SYN scan against a real network device (e.g. your router) for accurate results.
- Only scan systems you own or have explicit permission to test.

## Legal Disclaimer

This tool is for educational purposes and authorized security testing only. Scanning networks or devices without permission may be illegal in your jurisdiction.