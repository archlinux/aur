#!/usr/bin/python
"""Serve 0x40 Hues on localhost and open it in the default browser.

Chromium refuses to start the audio worker of a page opened from file://, hence
the web server. The page pings it for as long as it is open, and the server
quits once it has heard nothing for ten minutes.

With --public, other devices can connect too and the server runs until stopped.
"""

import argparse
import errno
import http.server
import io
import json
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

try:
    server = Server(("0.0.0.0" if public else "127.0.0.1", PORT), Handler)
except OSError as error:
    if error.errno != errno.EADDRINUSE:
        raise
    if public:
        sys.exit("0x40 Hues is already running. Stop it first: pkill 0x40-web")
    server = None  # Already running, so it only needs another tab

url = f"http://127.0.0.1:{PORT}/"
print("0x40 Hues is at", url)
if public:
    server.timeout = None  # Someone could connect at any time
    for address in network_addresses() or ["<address of this PC>"]:
        print(f"Other devices can open http://{address}:{PORT}/")
    print("Press Ctrl+C to stop")
webbrowser.open(url)

try:
    while server:
        server.handle_request()
except KeyboardInterrupt:
    pass
