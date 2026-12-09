from http.server import BaseHTTPRequestHandler
import os,hmac,base64
class handler(BaseHTTPRequestHandler):
    def do_GET(self):
        secret=os.environ.get('OMNI_PASSWORD',''); user=os.environ.get('OMNI_USER','owner'); expected='Basic '+base64.b64encode((user+':'+secret).encode()).decode()
        self.send_response(200 if secret and hmac.compare_digest(self.headers.get('Authorization',''),expected) else 401); self.send_header('Cache-Control','no-store'); self.end_headers()
