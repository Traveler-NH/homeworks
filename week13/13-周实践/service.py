"""本机定时教学服务：比较串行和线程；sleep 不是模型推理。"""
import argparse, json, time
from http.server import BaseHTTPRequestHandler, HTTPServer, ThreadingHTTPServer

class Handler(BaseHTTPRequestHandler):
    def log_message(self, fmt, *args): pass
    def do_GET(self):
        if self.path != '/work': self.send_error(404); return
        time.sleep(.05)
        data=json.dumps({'result':14,'kind':'fixed simulated work'}).encode()
        self.send_response(200); self.send_header('Content-Type','application/json'); self.send_header('Content-Length',str(len(data))); self.end_headers(); self.wfile.write(data)

def make_server(port,kind):
    cls=HTTPServer if kind=='serial' else ThreadingHTTPServer
    return cls(('127.0.0.1',port),Handler)

def main():
    p=argparse.ArgumentParser();p.add_argument('--mode',choices=['serial','threaded'],required=True);p.add_argument('--port',type=int,default=8130);a=p.parse_args()
    srv=make_server(a.port,a.mode);print(f'READY {a.mode} 127.0.0.1:{srv.server_port}',flush=True)
    try: srv.serve_forever()
    except KeyboardInterrupt: pass
    finally: srv.server_close()
if __name__=='__main__': main()
