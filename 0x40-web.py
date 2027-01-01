#!/usr/bin/python
"""Serve 0x40 Hues on localhost and open it in the default browser.

Chromium refuses to start the audio worker of a page opened from file://, hence
the web server. The page pings it for as long as it is open, and the server
quits once it has heard nothing for ten minutes.

With --public, other devices can connect too and the server runs until stopped.
It replaces a running server that isn't public.
"""

import argparse
import errno
import http.server
import io
import json
import os
import re
import select
import signal
import subprocess
import sys
import webbrowser

ROOT = "/usr/share/webapps/0x40-web"
PORT = 0x4040  # Fixed, because browsers keep the Hues settings per host and port
IDLE_TIMEOUT = 600
PING = b'<script>setInterval(() => fetch("/", {method: "HEAD"}), 60000)</script>'


class Handler(http.server.SimpleHTTPRequestHandler):
    def __init__(self, *args):
        super().__init__(*args, directory=ROOT)

    def send_head(self):
        if self.path.partition("?")[0] not in ("/", "/index.html"):
            return super().send_head()
        with open(f"{ROOT}/index.html", "rb") as file:
            page = file.read().replace(b"</head>", PING + b"</head>")
        self.send_response(200)
        self.send_header("Content-Type", "text/html")
        self.send_header("Content-Length", str(len(page)))
        self.end_headers()
        return io.BytesIO(page)

    def end_headers(self):
        # Always revalidate, or a package update could mix old and new files
        self.send_header("Cache-Control", "no-cache")
        super().end_headers()

    def log_message(self, *args):
        pass


class Server(http.server.ThreadingHTTPServer):
    timeout = IDLE_TIMEOUT

    def handle_timeout(self):
        sys.exit()

    def handle_error(self, request, client_address):
        # A tab that is closed while it's still loading is no error
        if not isinstance(sys.exception(), ConnectionError):
            super().handle_error(request, client_address)


def start_server(public):
    """Return a new server, or None if the one that is running already will do."""
    address = ("0.0.0.0" if public else "127.0.0.1", PORT)
    try:
        return Server(address, Handler)
    except OSError as error:
        if error.errno != errno.EADDRINUSE:
            raise
    if not public:
        return None

    sockets = subprocess.check_output(["ss", "-ltnp", f"sport = :{PORT}"], text=True)
    running = re.search(r'(\S+):\d+ .*"0x40-web",pid=(\d+)', sockets)
    if not running:
        sys.exit(f"Port {PORT} is in use by another program or user")
    if running[1] == "0.0.0.0":
        return None

    process = os.pidfd_open(int(running[2]))
    signal.pidfd_send_signal(process, signal.SIGCONT)  # In case it's suspended
    signal.pidfd_send_signal(process, signal.SIGTERM)
    select.select([process], [], [])  # Wait until it has quit
    return Server(address, Handler)


def ip(*args):
    return json.loads(subprocess.check_output(["ip", "-json", "-4", *args]))


def network_addresses():
    """Return the addresses of this PC that other devices are likely to reach.

    Those are on the interfaces that lead to a router, unlike Docker's or a VM's.
    """
    return {
        address["local"]
        for route in ip("route", "show", "default")
        for link in ip("address", "show", "dev", route["dev"])
        for address in link.get("addr_info", [])
    }


parser = argparse.ArgumentParser(description="Open 0x40 Hues in the default browser.")
parser.add_argument(
    "--public",
    action="store_true",
    help="accept connections from other devices too, and run until stopped",
)
public = parser.parse_args().public

server = start_server(public)
url = f"http://127.0.0.1:{PORT}/"
print("0x40 Hues is at", url)
if public:
    for address in network_addresses() or ["<address of this PC>"]:
        print(f"Other devices can open http://{address}:{PORT}/")
    if server:
        server.timeout = None  # Someone could connect at any time
        print("Press Ctrl+C to stop")
webbrowser.open(url)

try:
    while server:
        server.handle_request()
except KeyboardInterrupt:
    pass
