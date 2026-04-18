import socket

HTTP_PROBES = {80, 8080, 8000, 8443, 443}
FTP_PORTS = {21}
SMTP_PORTS = {25, 587, 465}
SSH_PORTS = {22}
POP3_PORTS = {110, 995}
IMAP_PORTS = {143, 993}


def _send_probe(sock: socket.socket, port: int) -> None:
    if port in HTTP_PROBES:
        sock.sendall(b"HEAD / HTTP/1.0\r\nHost: localhost\r\n\r\n")
    elif port in SMTP_PORTS or port in POP3_PORTS or port in IMAP_PORTS:
        pass
    else:
        sock.sendall(b"\r\n")


def grab_banner(host: str, port: int, timeout: float = 2.0) -> str:
    try:
        with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as sock:
            sock.settimeout(timeout)
            sock.connect((host, port))

            try:
                _send_probe(sock, port)
            except (BrokenPipeError, OSError):
                pass

            try:
                data = sock.recv(1024)
                if data:
                    banner = data.decode("utf-8", errors="replace").strip()
                    return _sanitize_banner(banner)
            except (socket.timeout, OSError):
                pass

    except (ConnectionRefusedError, socket.timeout, OSError):
        pass

    return ""


def _sanitize_banner(raw: str) -> str:
    lines = [line.strip() for line in raw.splitlines() if line.strip()]
    if not lines:
        return ""
    truncated = " | ".join(lines[:3])
    if len(truncated) > 120:
        truncated = truncated[:117] + "..."
    return truncated
