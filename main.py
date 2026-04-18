#!/usr/bin/env python3

import argparse
import sys
from scanner.scanner import PortScanner
from scanner.utils import resolve_target, validate_port_range, format_results_table, save_results


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        prog="portscanner",
        description="TCP Multi-threaded Port Scanner with Banner Grabbing",
        formatter_class=argparse.RawTextHelpFormatter,
        epilog=(
            "Examples:\n"
            "  python main.py --target scanme.nmap.org --start-port 1 --end-port 1024\n"
            "  python main.py --target 192.168.1.1 --start-port 20 --end-port 80 --threads 200 --timeout 1\n"
            "  python main.py --target example.com --start-port 1 --end-port 65535 --output results.txt\n"
        ),
    )
    parser.add_argument("--target", required=True, help="Target IP address or domain name")
    parser.add_argument("--start-port", type=int, default=1, help="Start of port range (default: 1)")
    parser.add_argument("--end-port", type=int, default=1024, help="End of port range (default: 1024)")
    parser.add_argument("--threads", type=int, default=100, help="Number of concurrent threads (default: 100)")
    parser.add_argument("--timeout", type=float, default=1.0, help="Socket timeout in seconds (default: 1.0)")
    parser.add_argument("--output", type=str, default=None, help="Save results to file (optional)")
    parser.add_argument("--no-banner", action="store_true", help="Disable banner grabbing (faster scans)")
    return parser


def main():
    parser = build_parser()
    args = parser.parse_args()

    try:
        ip = resolve_target(args.target)
    except ValueError as e:
        print(f"[ERROR] {e}")
        sys.exit(1)

    try:
        validate_port_range(args.start_port, args.end_port)
    except ValueError as e:
        print(f"[ERROR] {e}")
        sys.exit(1)

    if args.threads < 1 or args.threads > 1000:
        print("[ERROR] Thread count must be between 1 and 1000.")
        sys.exit(1)

    print(f"\n{'='*60}")
    print(f"  TCP Port Scanner")
    print(f"{'='*60}")
    print(f"  Target   : {args.target} ({ip})")
    print(f"  Ports    : {args.start_port} - {args.end_port}")
    print(f"  Threads  : {args.threads}")
    print(f"  Timeout  : {args.timeout}s")
    print(f"  Banners  : {'No' if args.no_banner else 'Yes'}")
    print(f"{'='*60}\n")

    scanner = PortScanner(
        target=ip,
        start_port=args.start_port,
        end_port=args.end_port,
        threads=args.threads,
        timeout=args.timeout,
        grab_banners=not args.no_banner,
    )

    results = scanner.run()

    if not results:
        print("  No open ports found.\n")
    else:
        print(format_results_table(results))

    if args.output:
        try:
            save_results(args.output, args.target, ip, args.start_port, args.end_port, results)
            print(f"\n  Results saved to: {args.output}")
        except IOError as e:
            print(f"\n[ERROR] Could not write output file: {e}")

    print(f"\n  Scan complete. {len(results)} open port(s) found.\n")


if __name__ == "__main__":
    main()
