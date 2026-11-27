import os, time, json
from http.server import BaseHTTPRequestHandler, HTTPServer
import psycopg2

def get_db():
    for _ in range(10):
        try:
            return psycopg2.connect(host=os.getenv('DB_HOST'), database='app', user='postgres', password=os.getenv('DB_PASS'))
        except:
            time.sleep(2)
    raise Exception('No DB')

conn = get_db()
cur = conn.cursor()
cur.execute('CREATE TABLE IF NOT EXISTS books (id SERIAL PRIMARY KEY, title TEXT, author TEXT);')
conn.commit()
conn.close()
print('Books Service started')

class Handler(BaseHTTPRequestHandler):
    def do_GET(self):
        if self.path == '/books':
            conn = get_db()
            cur = conn.cursor()
            cur.execute('SELECT id, title, author FROM books;')
            books = [{'id': r[0], 'title': r[1], 'author': r[2]} for r in cur.fetchall()]
            conn.close()
            self.send_response(200)
            self.send_header('Content-Type', 'application/json')
            self.end_headers()
            self.wfile.write(json.dumps(books).encode())
            
    def do_POST(self):
        if self.path == '/books':
            length = int(self.headers['Content-Length'])
            data = json.loads(self.rfile.read(length))
            conn = get_db()
            cur = conn.cursor()
            cur.execute('INSERT INTO books (title, author) VALUES (%s, %s) RETURNING id;', (data['title'], data['author']))
            book_id = cur.fetchone()[0]
            conn.commit()
            conn.close()
            self.send_response(201)
            self.send_header('Content-Type', 'application/json')
            self.end_headers()
            self.wfile.write(json.dumps({'id': book_id, 'title': data['title']}).encode())

HTTPServer(('0.0.0.0', 8082), Handler).serve_forever()