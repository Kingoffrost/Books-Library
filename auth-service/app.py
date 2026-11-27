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
cur.execute('CREATE TABLE IF NOT EXISTS users (id SERIAL PRIMARY KEY, name TEXT);')
conn.commit()
conn.close()
print('Auth Service started')

class Handler(BaseHTTPRequestHandler):
    def do_POST(self):
        if self.path == '/users':
            length = int(self.headers['Content-Length'])
            data = json.loads(self.rfile.read(length))
            conn = get_db()
            cur = conn.cursor()
            cur.execute('INSERT INTO users (name) VALUES (%s) RETURNING id;', (data['name'],))
            user_id = cur.fetchone()[0]
            conn.commit()
            conn.close()
            self.send_response(201)
            self.send_header('Content-Type', 'application/json')
            self.end_headers()
            self.wfile.write(json.dumps({'id': user_id, 'name': data['name']}).encode())

HTTPServer(('0.0.0.0', 8081), Handler).serve_forever()