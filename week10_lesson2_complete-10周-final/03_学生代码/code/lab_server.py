"""Synthetic loopback HTTP server, not a real AI model."""
from http.server import BaseHTTPRequestHandler,ThreadingHTTPServer
import hashlib,re
DATA=bytes(range(256))*4096
SHA=hashlib.sha256(DATA).hexdigest()
class Handler(BaseHTTPRequestHandler):
    def do_GET(self):
        if self.path=='/fail':self.send_error(503);return
        if self.path not in ['/model','/mirror','/no-range','/bad-range','/corrupt']:
            self.send_error(404);return
        data=DATA if self.path!='/corrupt' else b'x'*len(DATA)
        tag='"'+hashlib.sha256(data).hexdigest()+'"';start=0;status=200
        if self.headers.get('Range') and self.path!='/no-range' and self.headers.get('If-Range',tag)==tag:
            m=re.fullmatch(r'bytes=(\d+)-',self.headers['Range'])
            if not m:self.send_error(400);return
            start=int(m.group(1))
            if start>=len(data):
                self.send_response(416);self.send_header('Content-Range',f'bytes */{len(data)}');self.send_header('Content-Length','0');self.end_headers();return
            status=206
        self.send_response(status);self.send_header('Content-Length',str(len(data)-start))
        self.send_header('Accept-Ranges','bytes');self.send_header('ETag',tag)
        if status==206:self.send_header('Content-Range',f'bytes {start+(self.path=="/bad-range")}-{len(data)-1}/{len(data)}')
        self.end_headers();self.wfile.write(data[start:])
    def log_message(self,*args):pass
if __name__=='__main__':
    print('http://127.0.0.1:8765/model | synthetic bytes:',len(DATA),'SHA:',SHA,flush=True)
    ThreadingHTTPServer(('127.0.0.1',8765),Handler).serve_forever()
