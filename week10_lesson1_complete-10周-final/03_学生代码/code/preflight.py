import sys,socket,tempfile
from pathlib import Path
assert sys.version_info>=(3,9),'Python 3.9+ required'
with tempfile.TemporaryDirectory() as d:
 p=Path(d)/'test';p.write_bytes(b'ok');assert p.read_bytes()==b'ok'
with socket.socket() as s:s.bind(('127.0.0.1',0))
print('PASS: version, writable temp, loopback bind; start server to check port 8765.')
