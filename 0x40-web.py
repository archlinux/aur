#!/usr/bin/python
"""Serve 0x40 Hues on localhost and open it in the default browser.

Chromium refuses to start the audio worker of a page opened from file://, hence
the web server. The page pings it for as long as it is open, and the server
quits once it has heard nothing for ten minutes.
"""

import errno
import http.server
import io
import sys
import webbrowser

ROOT = "/usr/share/webapps/0x40-web"
HOST = "127.0.0.1"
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


try:
    server = Server((HOST, PORT), Handler)
except OSError as error:
    if error.errno != errno.EADDRINUSE:
        raise
    server = None  # Already running, so it only needs another tab

url = f"http://{HOST}:{PORT}/"
print("0x40 Hues is at", url)
webbrowser.open(url)

try:
    while server:
        server.handle_request()
except KeyboardInterrupt:
    pass
