# `net-recon-scanner`

A lightweight, zero-dependency Python 3 TCP port scanner and service banner grabber built for local network diagnostics and infrastructure auditing.

### Features
* Resolves hostnames to IPv4 addresses using Python's built-in `socket` library
* Scans common infrastructure and service ports (`21`, `22`, `53`, `80`, `443`, `3306`, `3389`, `8080`)
* Attempts basic service banner grabbing on open ports

### Usage
```bash
python scanner.py 127.0.0.1
```

### Disclaimer
Built strictly for educational purposes and authorized local network diagnostics.
