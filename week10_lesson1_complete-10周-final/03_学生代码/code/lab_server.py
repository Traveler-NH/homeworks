"""Synthetic loopback HTTP server; not a real AI model."""
from http.server import BaseHTTPRequestHandler,ThreadingHTTPServer
import hashlib,re
DATA=bytes(range(256))*4096
SHA=hashlib.sha256(DATA).hexdigest()
class Handler(BaseHTTPRequestHandler):
    def do_GET(self):
        if self.path=='/fail':self.send_error(503);return
        if self.path not in ['/model','/mirror','/no-range']:
            self.send_error(404);return
        start=0;status=200
        if self.headers.get('Range') and self.path!='/no-range':
            m=re.fullmatch(r'bytes=(\d+)-',self.headers['Range'])
            if not m:self.send_error(400);return
            start=int(m.group(1))
            if start>=len(DATA):
                self.send_response(416);self.send_header('Content-Range',f'bytes */{len(DATA)}');self.send_header('Content-Length','0');self.end_headers();return
            status=206
        self.send_response(status);self.send_header('Content-Length',str(len(DATA)-start))
        self.send_header('Accept-Ranges','bytes');self.send_header('ETag','"'+SHA+'"')
        if status==206:self.send_header('Content-Range',f'bytes {start}-{len(DATA)-1}/{len(DATA)}')
        self.end_headers();self.wfile.write(DATA[start:])
    def log_message(self,*args):pass
if __name__=='__main__':
    print('Local server http://127.0.0.1:8765/model',flush=True)
    print('Synthetic bytes:',len(DATA),'SHA256:',SHA,flush=True)
    ThreadingHTTPServer(('127.0.0.1',8765),Handler).serve_forever()
