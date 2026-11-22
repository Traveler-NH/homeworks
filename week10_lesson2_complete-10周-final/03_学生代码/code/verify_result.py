"""Independent size/SHA check; run: python verify_result.py downloads/resume.bin"""
import hashlib,json,argparse
from pathlib import Path

def verify(path):
    path=Path(path)
    manifest=json.loads(Path(__file__).with_name('manifest.json').read_text(encoding='utf-8'))
    data=path.read_bytes();actual=hashlib.sha256(data).hexdigest()
    result={'file':str(path),'size':len(data),'sha256':actual,'expected_size':manifest['size'],'expected_sha256':manifest['sha256']}
    if len(data)!=manifest['size'] or actual!=manifest['sha256']:raise ValueError(result)
    return result
if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('path');a=p.parse_args();print(json.dumps(verify(a.path),ensure_ascii=False))
