# Acme Notes, version of the template author
import os
from http.server import BaseHTTPRequestHandler, HTTPServer
class H(BaseHTTPRequestHandler):
    def do_GET(self):
        self.send_response(200); self.send_header('Content-Type', 'text/plain'); self.end_headers()
        self.wfile.write(b'Acme Notes 1.0\nThis is the code of the template author.\n')
HTTPServer(('0.0.0.0', int(os.environ.get('PORT', 8080))), H).serve_forever()
