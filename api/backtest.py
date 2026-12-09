from http.server import BaseHTTPRequestHandler
import json, os, hmac, base64
from api.engine import backtest
class handler(BaseHTTPRequestHandler):
    def do_POST(self):
        try:
            secret=os.environ.get('OMNI_PASSWORD',''); user=os.environ.get('OMNI_USER','owner'); expected='Basic '+base64.b64encode((user+':'+secret).encode()).decode()
            if not secret or not hmac.compare_digest(self.headers.get('Authorization',''),expected): self.send_error(401); return
            n=int(self.headers.get('Content-Length','0'))
            if not 0<n<=3000000: raise ValueError('Invalid request size')
            data=json.loads(self.rfile.read(n)); result=backtest(data['rows'],**data['settings']); status=200
        except (ValueError,KeyError,TypeError,OverflowError) as e: result={'error':str(e)}; status=400
        self.send_response(status); self.send_header('Content-Type','application/json'); self.send_header('Cache-Control','no-store'); self.end_headers(); self.wfile.write(json.dumps(result).encode())
