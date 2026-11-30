import socket
import sys
from datetime import datetime

COMMON_PORTS = {
    21: "FTP",
    22: "SSH",
    23: "Telnet",
    25: "SMTP",
    53: "DNS",
    80: "HTTP",
    110: "POP3",
    143: "IMAP",
    443: "HTTPS",
    3306: "MySQL",
    3389: "RDP",
    8080: "HTTP-Proxy",
}


def grab_banner(sock):
    try:
        sock.send(b"HEAD / HTTP/1.0\r\n\r\n")
        banner = sock.recv(1024).decode(errors="ignore").strip()
        return banner.splitlines()[0] if banner else "No banner"
    except Exception:
        return "No banner"


def scan_target(target_ip, ports):
    print("-" * 60)
    print(f"Target IP   : {target_ip}")
    print(f"Scan Started: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
    print("-" * 60)

    open_ports = 0

    for port in ports:
        sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        sock.settimeout(0.8)
        result = sock.connect_ex((target_ip, port))

        if result == 0:
            service = COMMON_PORTS.get(port, "Unknown")
            banner = grab_banner(sock)
            print(f"[OPEN] Port {port:<5} ({service:<10}) | {banner}")
            open_ports += 1

        sock.close()

    print("-" * 60)
    print(f"Scan complete. {open_ports} open port(s) found.")


if __name__ == "__main__":
    if len(sys.argv) != 2:
        print("Usage: python scanner.py <target_ip_or_hostname>")
        print("Example: python scanner.py 127.0.0.1")
        sys.exit(1)

    target = sys.argv[1]
    try:
        resolved_ip = socket.gethostbyname(target)
        scan_target(resolved_ip, COMMON_PORTS.keys())
    except socket.gaierror:
        print(f"[ERROR] Could not resolve hostname: {target}")
        sys.exit(1)
