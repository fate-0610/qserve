"""qserve: share a folder over your LAN. Scan the QR code, grab the files."""

import argparse
import functools
import os
import socket
import sys
from http.server import SimpleHTTPRequestHandler, ThreadingHTTPServer

import qrcode


def lan_ip():
    """Best-effort local IP reachable from the LAN (no packets are sent)."""
    try:
        with socket.socket(socket.AF_INET, socket.SOCK_DGRAM) as s:
            s.connect(("8.8.8.8", 80))
            return s.getsockname()[0]
    except OSError:
        return "127.0.0.1"


def make_server(directory, port):
    handler = functools.partial(SimpleHTTPRequestHandler, directory=directory)
    return ThreadingHTTPServer(("0.0.0.0", port), handler)


def print_qr(url):
    qr = qrcode.QRCode(border=2)
    qr.add_data(url)
    qr.make(fit=True)
    qr.print_ascii(invert=True)


def main(argv=None):
    # QR block characters need UTF-8; Windows pipes/consoles may default to GBK etc.
    sys.stdout.reconfigure(encoding="utf-8")
    parser = argparse.ArgumentParser(
        prog="qserve",
        description="Serve a folder on your LAN; scan the QR code from your phone to download files.",
    )
    parser.add_argument("path", nargs="?", default=".", help="folder to share (default: current directory)")
    parser.add_argument("-p", "--port", type=int, default=8000, help="port to listen on (0 = pick a free one)")
    args = parser.parse_args(argv)

    directory = os.path.abspath(args.path)
    if not os.path.isdir(directory):
        parser.error(f"not a folder: {directory}")

    try:
        server = make_server(directory, args.port)
    except OSError as exc:
        sys.exit(
            f"qserve: cannot listen on port {args.port}: {exc}\n"
            "Tip: try another port, or -p 0 to pick a free one."
        )

    port = server.server_port
    url = f"http://{lan_ip()}:{port}/"
    print(f"Serving {directory}")
    print(f"On this computer : http://127.0.0.1:{port}/")
    print(f"On your phone    : {url}")
    print_qr(url)
    print("Scan the QR code (same Wi-Fi), or open the link. Ctrl+C stops the server.")
    try:
        server.serve_forever()
    except KeyboardInterrupt:
        print("\nStopped.")
    finally:
        server.server_close()


if __name__ == "__main__":
    main()
