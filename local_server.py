"""Local authenticated development server; bind to loopback only."""
from http.server import SimpleHTTPRequestHandler, ThreadingHTTPServer
from api.login import handler as Login
from api.backtest import handler as Backtest
import os, getpass
from pathlib import Path
class Handler(SimpleHTTPRequestHandler):
    def do_GET(self):
        if self.path == '/api/login': return Login.do_GET(self)
        if self.path.startswith('/api/'): return self.send_error(404)
        return super().do_GET()
    def do_POST(self):
        if self.path == '/api/backtest': return Backtest.do_POST(self)
        return self.send_error(404)
if __name__ == '__main__':
    os.chdir(Path(__file__).resolve().parent)
    os.environ.setdefault('OMNI_USER', input('Owner username [owner]: ').strip() or 'owner')
    if not os.environ.get('OMNI_PASSWORD'):
        os.environ['OMNI_PASSWORD'] = getpass.getpass('Owner password: ')
    if not os.environ['OMNI_PASSWORD']: raise SystemExit('Password required')
    print('Open http://localhost:8000')
    ThreadingHTTPServer(('127.0.0.1',8000),Handler).serve_forever()
