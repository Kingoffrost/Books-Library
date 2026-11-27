import os, json
from http.server import BaseHTTPRequestHandler, HTTPServer
import urllib.request

BOOKS_URL = os.getenv('BOOKS_URL')

class Handler(BaseHTTPRequestHandler):
    def do_POST(self):
        if self.path == '/loan':
            print("LOANS SERVICE: Запрос на выдачу книги. Обращаюсь к Books Service...")
            req = urllib.request.Request(f'{BOOKS_URL}/books', method='GET')
            try:
                with urllib.request.urlopen(req) as res:
                    books = json.loads(res.read().decode())
                    self.send_response(200)
                    self.send_header('Content-Type', 'application/json')
                    self.end_headers()
                    self.wfile.write(json.dumps({'status': 'success', 'available_books': len(books)}).encode())
            except Exception as e:
                self.send_response(500)
                self.end_headers()
                self.wfile.write(str(e).encode())

HTTPServer(('0.0.0.0', 8083), Handler).serve_forever()