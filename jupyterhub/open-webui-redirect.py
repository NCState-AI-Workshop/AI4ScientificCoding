#!/usr/bin/env python3
import http.server
import sys

PORT = int(sys.argv[1])
TARGET_URL = "https://srp-opencode.nairr240257.projects.jetstream-cloud.org"

class RedirectHandler(http.server.BaseHTTPRequestHandler):
    def do_GET(self):
        self.send_response(302)
        self.send_header('Location', TARGET_URL)
        self.end_headers()
    def log_message(self, *args):
        pass

http.server.HTTPServer(('0.0.0.0', PORT), RedirectHandler).serve_forever()
