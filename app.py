import json
import sqlite3
from contextlib import closing
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer


def operate(db, method, path, body=None):
    with closing(sqlite3.connect(db)) as conn, conn:
        conn.row_factory = sqlite3.Row
        conn.execute('CREATE TABLE IF NOT EXISTS tasks (id INTEGER PRIMARY KEY, title TEXT NOT NULL, done INTEGER DEFAULT 0)')
        if path == '/tasks' and method == 'GET':
            return 200, [dict(row) for row in conn.execute('SELECT * FROM tasks ORDER BY id')]
        if path == '/tasks' and method == 'POST':
            title = body.get('title') if isinstance(body,dict) else None
            if not isinstance(title,str) or not 1 <= len(title.strip()) <= 200:
                return 400, {'error':'Title required (1–200 characters)'}
            task = conn.execute('INSERT INTO tasks(title) VALUES (?)',(title.strip(),)).lastrowid
            return 201, {'id':task,'title':title.strip(),'done':0}
        if method == 'PATCH' and path.startswith('/tasks/') and path[7:].isdigit() and len(path[7:]) <= 18:
            cursor = conn.execute('UPDATE tasks SET done=1 WHERE id=?',(int(path[7:]),))
            return (200,{'done':1}) if cursor.rowcount else (404,{'error':'Task not found'})
        return 404, {'error':'Not found'}

class Handler(BaseHTTPRequestHandler):
    def dispatch(self):
        try:
            size = int(self.headers.get('Content-Length','0'))
            if not 0 <= size <= 8192:
                raise ValueError()
            body = json.loads(self.rfile.read(size)) if size else None
            status, result = operate('tasks.db',self.command,self.path,body)
        except ValueError:
            status, result = 400, {'error':'Invalid request body'}
        data = json.dumps(result).encode()
        self.send_response(status)
        self.send_header('Content-Type','application/json')
        self.send_header('Content-Length',str(len(data)))
        self.end_headers()
        self.wfile.write(data)
    do_GET = do_POST = do_PATCH = dispatch

if __name__ == '__main__':
    ThreadingHTTPServer(('127.0.0.1',8000),Handler).serve_forever()
