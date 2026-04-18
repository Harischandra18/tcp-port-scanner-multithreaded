import socket
from datetime import datetime
from typing import List

COMMON_SERVICES = {
    21: "FTP",
    22: "SSH",
    23: "Telnet",
    25: "SMTP",
    53: "DNS",
    67: "DHCP",
    68: "DHCP",
    69: "TFTP",
    80: "HTTP",
    110: "POP3",
    111: "RPC",
    119: "NNTP",
    123: "NTP",
    135: "MSRPC",
    137: "NetBIOS-NS",
    138: "NetBIOS-DGM",
    139: "NetBIOS-SSN",
    143: "IMAP",
    161: "SNMP",
    162: "SNMP-Trap",
    179: "BGP",
    194: "IRC",
    389: "LDAP",
    443: "HTTPS",
    445: "SMB",
    465: "SMTPS",
    500: "IKE",
    514: "Syslog",
    515: "LPD",
    587: "SMTP-Submission",
    631: "IPP",
    636: "LDAPS",
    993: "IMAPS",
    995: "POP3S",
    1080: "SOCKS",
    1194: "OpenVPN",
    1433: "MSSQL",
    1521: "Oracle",
    1723: "PPTP",
    2049: "NFS",
    2181: "Zookeeper",
    2375: "Docker",
    2376: "Docker-TLS",
    3000: "Dev-Server",
    3306: "MySQL",
    3389: "RDP",
    4444: "Metasploit",
    5000: "Flask/Dev",
    5432: "PostgreSQL",
    5900: "VNC",
    5985: "WinRM-HTTP",
    5986: "WinRM-HTTPS",
    6379: "Redis",
    6443: "Kubernetes-API",
    7001: "WebLogic",
    8080: "HTTP-Alt",
    8443: "HTTPS-Alt",
    8888: "Jupyter",
    9000: "PHP-FPM",
    9200: "Elasticsearch",
    9300: "Elasticsearch-Cluster",
    27017: "MongoDB",
    27018: "MongoDB",
    50070: "Hadoop-HDFS",
}


def resolve_target(target: str) -> str:
    try:
        ip = socket.gethostbyname(target)
        return ip
    except socket.gaierror:
        raise ValueError(f"Unable to resolve host: '{target}'")


def validate_port_range(start: int, end: int) -> None:
    if not (1 <= start <= 65535):
        raise ValueError(f"Start port {start} is out of range (1–65535).")
    if not (1 <= end <= 65535):
        raise ValueError(f"End port {end} is out of range (1–65535).")
    if start > end:
        raise ValueError(f"Start port ({start}) must be less than or equal to end port ({end}).")


def get_service_name(port: int) -> str:
    if port in COMMON_SERVICES:
        return COMMON_SERVICES[port]
    try:
        return socket.getservbyport(port, "tcp")
    except OSError:
        return "Unknown"


def format_results_table(results: list) -> str:
    if not results:
        return ""

    header = f"\n  {'PORT':<8} {'STATUS':<10} {'SERVICE':<20} {'BANNER'}"
    separator = f"  {'-'*8} {'-'*10} {'-'*20} {'-'*40}"
    rows = []

    for r in results:
        banner_display = r.banner if r.banner else "-"
        rows.append(f"  {r.port:<8} {r.status:<10} {r.service:<20} {banner_display}")

    return "\n".join([header, separator] + rows) + "\n"


def save_results(filepath: str, target: str, ip: str, start_port: int, end_port: int, results: list) -> None:
    timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    with open(filepath, "w") as f:
        f.write(f"TCP Port Scan Report\n")
        f.write(f"{'='*60}\n")
        f.write(f"Target     : {target} ({ip})\n")
        f.write(f"Port Range : {start_port} - {end_port}\n")
        f.write(f"Timestamp  : {timestamp}\n")
        f.write(f"Open Ports : {len(results)}\n")
        f.write(f"{'='*60}\n\n")
        f.write(f"{'PORT':<8} {'STATUS':<10} {'SERVICE':<20} {'BANNER'}\n")
        f.write(f"{'-'*8} {'-'*10} {'-'*20} {'-'*40}\n")
        for r in results:
            banner_display = r.banner if r.banner else "-"
            f.write(f"{r.port:<8} {r.status:<10} {r.service:<20} {banner_display}\n")
