import os, json
from http.server import BaseHTTPRequestHandler, HTTPServer
import urllib.request

AUTH_URL = os.getenv('AUTH_URL')
BOOKS_URL = os.getenv('BOOKS_URL')
LOANS_URL = os.getenv('LOANS_URL')

class Handler(BaseHTTPRequestHandler):
    def end_headers(self):
        self.send_header('Access-Control-Allow-Origin', '*')
        self.send_header('Access-Control-Allow-Methods', 'GET, POST, OPTIONS')
        self.send_header('Access-Control-Allow-Headers', 'Content-Type')
        super().end_headers()

    def do_OPTIONS(self):
        self.send_response(200)
        self.end_headers()

    def forward(self, url, method="GET", body=None):
        req = urllib.request.Request(url, method=method, data=body)
        if body: req.add_header('Content-Type', 'application/json')
        try:
            with urllib.request.urlopen(req) as res:
                self.send_response(res.status)
                self.send_header('Content-Type', 'application/json')
                self.end_headers()
                self.wfile.write(res.read())
        except Exception as e:
            self.send_response(500)
            self.end_headers()
            self.wfile.write(str(e).encode())

    def do_GET(self):
        if self.path == '/users':
            self.forward(f"{AUTH_URL}/users")
        elif self.path.startswith('/books'):
            self.forward(f"{BOOKS_URL}{self.path}")
        else:
            self.send_response(404)
            self.end_headers()

    def do_POST(self):
        length = int(self.headers.get('Content-Length', 0))
        body = self.rfile.read(length) if length > 0 else None
        
        if self.path == '/users':
            self.forward(f"{AUTH_URL}/users", "POST", body)
        elif self.path.startswith('/books'):
            self.forward(f"{BOOKS_URL}{self.path}", "POST", body)
        elif self.path == '/loan':
            self.forward(f"{LOANS_URL}/loan", "POST", body)
        else:
            self.send_response(404)
            self.end_headers()

server = HTTPServer(('0.0.0.0', 8080), Handler)
print("Gateway started on port 8080 (CORS enabled)")
server.serve_forever()