import socket
import time
from concurrent.futures import ThreadPoolExecutor, as_completed
from dataclasses import dataclass, field
from typing import List, Optional

from scanner.banner import grab_banner
from scanner.utils import get_service_name


@dataclass
class ScanResult:
    port: int
    status: str
    service: str
    banner: str = ""


class PortScanner:
    def __init__(
        self,
        target: str,
        start_port: int,
        end_port: int,
        threads: int = 100,
        timeout: float = 1.0,
        grab_banners: bool = True,
    ):
        self.target = target
        self.start_port = start_port
        self.end_port = end_port
        self.threads = threads
        self.timeout = timeout
        self.grab_banners = grab_banners
        self._open_ports: List[ScanResult] = []

    def _scan_port(self, port: int) -> Optional[ScanResult]:
        try:
            with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as sock:
                sock.settimeout(self.timeout)
                result = sock.connect_ex((self.target, port))
                if result == 0:
                    service = get_service_name(port)
                    banner = ""
                    if self.grab_banners:
                        banner = grab_banner(self.target, port, self.timeout)
                    return ScanResult(port=port, status="OPEN", service=service, banner=banner)
        except (socket.timeout, ConnectionRefusedError):
            return None
        except OSError:
            return None
        return None

    def run(self) -> List[ScanResult]:
        total_ports = self.end_port - self.start_port + 1
        scanned = 0
        results: List[ScanResult] = []

        print(f"  Scanning {total_ports} ports...\n")

        start_time = time.time()

        with ThreadPoolExecutor(max_workers=self.threads) as executor:
            futures = {
                executor.submit(self._scan_port, port): port
                for port in range(self.start_port, self.end_port + 1)
            }

            for future in as_completed(futures):
                scanned += 1
                result = future.result()
                if result:
                    results.append(result)
                    print(f"  [+] Port {result.port:<6} OPEN   {result.service}")

                if scanned % 500 == 0 or scanned == total_ports:
                    elapsed = time.time() - start_time
                    rate = scanned / elapsed if elapsed > 0 else 0
                    print(f"  Progress: {scanned}/{total_ports} ports scanned ({rate:.0f} ports/sec)", end="\r")

        elapsed = time.time() - start_time
        print(f"\n  Completed in {elapsed:.2f}s\n")

        results.sort(key=lambda r: r.port)
        return results
