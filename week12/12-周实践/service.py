"""仅本机教学 HTTP 服务；教学计算不是 AI 模型或生产服务。"""
import argparse
import json
from http.server import BaseHTTPRequestHandler, HTTPServer
from pathlib import Path
import student_policy as policy

LIMIT = 1024

class Handler(BaseHTTPRequestHandler):
    def log_message(self, fmt, *args):
        pass

    def respond(self, status, obj):
        body = json.dumps(obj, ensure_ascii=True).encode('utf-8')
        self.send_response(status)
        self.send_header('Content-Type', 'application/json; charset=utf-8')
        self.send_header('Content-Length', str(len(body)))
        self.end_headers()
        self.wfile.write(body)

    def do_GET(self):
        if self.path == '/health':
            self.respond(200, {'status':'ok'})
        else:
            self.respond(404, {'error':'not found'})

    def do_POST(self):
        if self.path != '/predict':
            self.respond(404, {'error':'not found'}); return
        try:
            raw = self.headers.get('Content-Length')
            if raw is None or not raw.isascii() or not raw.isdecimal() or not 1 <= int(raw) <= LIMIT:
                raise ValueError('invalid Content-Length')
            if self.headers.get_content_type() != 'application/json':
                raise ValueError('expected application/json')
            data = self.rfile.read(int(raw))
            if len(data) != int(raw):
                raise ValueError('incomplete body')
            payload = json.loads(data.decode('utf-8'))
            values = policy.validate(payload)
            result = policy.predict(values)
            record = {'values':values, 'result':result}
            with self.server.record_path.open('a', encoding='utf-8') as f:
                f.write(json.dumps(record, ensure_ascii=True)+'\n')
            self.respond(200, record)
        except (ValueError, UnicodeDecodeError, json.JSONDecodeError):
            self.respond(400, {'error':'invalid request'})
        except (OSError, NotImplementedError):
            self.respond(500, {'error':'service unavailable'})


def make_server(port, record_path):
    srv = HTTPServer(('127.0.0.1',port), Handler)
    srv.record_path = Path(record_path)
    return srv


def main():
    p=argparse.ArgumentParser(); p.add_argument('--port',type=int,default=8120); p.add_argument('--records',default='records.jsonl')
    a=p.parse_args(); srv=make_server(a.port,a.records)
    print(f'READY http://127.0.0.1:{srv.server_port}',flush=True)
    try: srv.serve_forever()
    except KeyboardInterrupt: pass
    finally: srv.server_close()

if __name__ == '__main__': main()
